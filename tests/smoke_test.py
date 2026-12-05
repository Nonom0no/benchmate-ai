"""Smoke test offline (tanpa internet / API key / model embedding sungguhan).

Menguji: (1) 4 tool MCP lewat stdio sungguhan, (2) pipeline ingest+search RAG dengan embedder palsu,
(3) loop agent dengan LLM palsu. Jalankan dari root proyek:  python tests/smoke_test.py
"""
import asyncio
import hashlib
import json
import math
import re
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import config  # noqa: E402
from mcp import ClientSession, StdioServerParameters  # noqa: E402
from mcp.client.stdio import stdio_client  # noqa: E402


# ---------------------------------------------------------------- 1. MCP
async def mcp_call(session, name, **args):
    res = await session.call_tool(name, arguments=args)
    return json.loads("".join(c.text for c in res.content))


async def test_mcp():
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "mcp_server" / "server.py")])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            names = sorted(t.name for t in (await s.list_tools()).tools)
            assert names == ["cek_stok_komponen", "kondisi_ruangan", "status_build", "telemetri_burnin"], names

            d = await mcp_call(s, "cek_stok_komponen", kata_kunci="750W")
            assert d["komponen"][0]["status_stok"] == "HABIS", d
            d = await mcp_call(s, "cek_stok_komponen", hanya_menipis=True)
            assert d["jumlah"] >= 5
            d = await mcp_call(s, "cek_stok_komponen", kata_kunci="tidak-ada-komponen-ini")
            assert d["ditemukan"] is False

            d = await mcp_call(s, "status_build", build_id="b19")
            assert d["build"]["build_id"] == "B-019" and d["komponen"]["psu"]["watt_psu"] == 550
            assert d["burnin_terakhir"]["power_persen_psu"] > 85
            d = await mcp_call(s, "status_build", build_id="B-099")
            assert d["ditemukan"] is False
            d = await mcp_call(s, "status_build", status="gagal_burnin")
            assert {b["build_id"] for b in d["builds"]} == {"B-017", "B-019", "B-021"}
            d = await mcp_call(s, "status_build", build_id="B-025")
            assert d["komponen"]["motherboard"]["tipe_ram"] == "DDR5" and d["komponen"]["ram"]["tipe_ram"] == "DDR4"

            d = await mcp_call(s, "telemetri_burnin", build_id="B-017")
            assert d["ringkasan_run"]["gpu_temp_max_c"] >= 90 and d["ringkasan_run"]["throttling_terdeteksi"] == 1
            assert len(d["telemetri"]) == 25
            d = await mcp_call(s, "telemetri_burnin", build_id="B-024")
            assert d["ditemukan"] is False and "belum pernah" in d["pesan"]

            d = await mcp_call(s, "kondisi_ruangan", bench_id="4", jam_terakhir=6)
            b = d["bench"][0]
            assert b["pembacaan_terakhir"]["kelembapan_rh"] < 40 and b["pembacaan_ionizer_mati"] > 0
            d = await mcp_call(s, "kondisi_ruangan")
            assert len(d["bench"]) == 6
            d = await mcp_call(s, "kondisi_ruangan", bench_id="BENCH-9")
            assert d["ditemukan"] is False
    print("[OK] MCP: 4 tool, kasus normal + data kosong + ID tidak valid")


# ---------------------------------------------------------------- 2. RAG (embedder palsu)
def fake_vec(text: str, dim=512):
    v = [0.0] * dim
    for tok in re.findall(r"[a-z0-9]{4,}", text.lower()):
        v[int(hashlib.md5(tok.encode()).hexdigest(), 16) % dim] += 1.0
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


def test_rag():
    from rag import ingest, search
    chunks = ingest.load_chunks()
    assert len(chunks) >= 40, len(chunks)
    assert all(c["meta"]["sumber"].endswith(".md") and c["meta"]["bagian"] for c in chunks)
    with tempfile.TemporaryDirectory() as tmp, \
            patch.object(config, "CHROMA_DIR", Path(tmp)), patch.object(config, "RAG_MIN_SCORE", 0.2), \
            patch("rag.embedder.embed_documents", lambda ts: [fake_vec(t) for t in ts]), \
            patch("rag.embedder.embed_query", fake_vec):
        assert ingest.main() == 0
        r = search.search_docs("batas suhu GPU lulus burn-in")
        assert r["ditemukan"] and r["hasil"][0]["sumber"] == "07_kriteria_burnin.md", r
        r = search.search_docs("kelembapan bench ESD ionizer")
        assert "03_sop_esd.md" in {h["sumber"] for h in r["hasil"]}, r
        r = search.search_docs("xylophone quasar zeppelin")
        assert r["ditemukan"] is False
    with tempfile.TemporaryDirectory() as tmp, patch.object(config, "CHROMA_DIR", Path(tmp)):
        assert "belum dibuat" in search.search_docs("apa saja")["error"]
    print(f"[OK] RAG: {len(chunks)} chunk, ingest+search, 'tidak ditemukan', index belum ada")


# ---------------------------------------------------------------- 3. Agent (LLM palsu)
def _tc(i, name, args):
    return SimpleNamespace(id=f"call_{i}", function=SimpleNamespace(name=name, arguments=json.dumps(args)))


class FakeLLM:
    def __init__(self, *a, **k):
        self.calls = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, **kw):
        self.calls += 1
        if self.calls == 1:
            tcs = [_tc(1, "status_build", {"build_id": "B-019"}), _tc(2, "search_docs", {"query": "kriteria daya PSU burn-in"}),
                   _tc(3, "cek_stok_komponen", {"kata_kunci": "750W"})]
            msg = SimpleNamespace(content=None, tool_calls=tcs)
        else:
            roles = [m["role"] for m in kw["messages"]]
            assert roles.count("tool") == 3, roles
            msg = SimpleNamespace(content="Jawaban uji.\n\nSumber: ...", tool_calls=None)
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)])


def test_agent():
    from app import agent
    fake_search = lambda q, k=None: {"ditemukan": True, "hasil": [  # noqa: E731
        {"sumber": "02_psu_dan_power_budget.md", "dokumen": "x", "bagian": "Pemeriksaan saat burn-in", "skor": 0.9, "teks": "..."}]}
    with patch("openai.OpenAI", FakeLLM), patch.object(config, "GROQ_API_KEY", "dummy"), patch.object(agent, "search_docs", fake_search):
        out = agent.run_agent_sync("B-019 kenapa gagal?", [])
    assert out["error"] is None and out["answer"].startswith("Jawaban uji"), out
    assert [t["name"] for t in out["tool_calls"]] == ["status_build", "search_docs", "cek_stok_komponen"]
    assert out["tool_calls"][2]["result"]["komponen"][0]["status_stok"] == "HABIS"
    assert out["sources"][0]["sumber"] == "02_psu_dan_power_budget.md"
    # guard input
    assert "kosong" in agent.run_agent_sync("   ")["answer"]
    assert "terlalu panjang" in agent.run_agent_sync("x" * 2000)["answer"]
    with patch.object(config, "GROQ_API_KEY", ""):
        assert "GROQ_API_KEY" in agent.run_agent_sync("halo")["error"]
    print("[OK] Agent: router memanggil 3 tool (MCP + RAG), bukti terkumpul, guard input & API key")


if __name__ == "__main__":
    asyncio.run(test_mcp())
    test_rag()
    test_agent()
    print("\nSEMUA SMOKE TEST LULUS")
