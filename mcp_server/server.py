"""MCP Server Benchmate Build Lab (transport stdio).

Menyediakan 4 tool yang membaca data terstruktur dari SQLite (read-only):
  - cek_stok_komponen
  - status_build
  - telemetri_burnin
  - kondisi_ruangan

Jalankan manual (untuk uji):  python mcp_server/server.py
Biasanya dijalankan otomatis oleh aplikasi Streamlit sebagai subprocess.
"""
import functools
import json
import re
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mcp.server.fastmcp import FastMCP  # noqa: E402

import config  # noqa: E402

mcp = FastMCP("benchmate-workshop")

STATUS_BUILD = ["antri_rakit", "dirakit", "burn_in", "qc", "siap_kirim", "dikirim", "gagal_burnin"]


# ------------------------------------------------------------------ helper
class DataTidakTersedia(Exception):
    pass


def _conn() -> sqlite3.Connection:
    if not config.DB_PATH.exists():
        raise DataTidakTersedia(
            f"Database tidak ditemukan di {config.DB_PATH}. Jalankan: python scripts/generate_data.py")
    con = sqlite3.connect(f"file:{config.DB_PATH.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def _clean(row) -> dict:
    return {k: v for k, v in dict(row).items() if v is not None}


def _out(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, default=str)


def _norm_build(value: str) -> str | None:
    m = re.search(r"(\d+)", value or "")
    return f"B-{int(m.group(1)):03d}" if m else None


def _norm_bench(value: str) -> str | None:
    m = re.search(r"(\d+)", value or "")
    return f"BENCH-{int(m.group(1))}" if m else None


def _now(con) -> datetime:
    row = con.execute("SELECT value FROM meta WHERE key='referensi_waktu'").fetchone()
    return datetime.strptime(row["value"], "%Y-%m-%d %H:%M") if row else datetime.now()


def _status_stok(qty: int, min_stok: int) -> str:
    return "HABIS" if qty == 0 else ("MENIPIS" if qty < min_stok else "AMAN")


def _safe(fn):
    """Bungkus tool agar error jadi pesan yang bisa dipahami, bukan crash."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except DataTidakTersedia as e:
            return _out({"ditemukan": False, "error": str(e)})
        except sqlite3.Error as e:
            return _out({"ditemukan": False, "error": f"Gagal membaca database: {e}"})
    return wrapper


# ------------------------------------------------------------------ tools
@mcp.tool()
@_safe
def cek_stok_komponen(kategori: str = "", kata_kunci: str = "", hanya_menipis: bool = False) -> str:
    """Cek stok komponen di gudang Benchmate Build Lab beserta spesifikasi teknisnya.

    Args:
        kategori: Filter kategori. Pilihan: CPU, GPU, Motherboard, RAM, SSD, PSU, Cooler, Casing, Aksesoris. Kosongkan untuk semua.
        kata_kunci: Cari di SKU, merek, model, atau spesifikasi (contoh: "750W", "DDR5", "4070"). Kosongkan untuk semua.
        hanya_menipis: Jika true, hanya tampilkan komponen berstatus MENIPIS atau HABIS.
    Returns: JSON berisi daftar komponen dengan qty_stok, min_stok, status_stok (AMAN/MENIPIS/HABIS), dan spesifikasi.
    """
    con = _conn()
    sql, params = "SELECT * FROM komponen WHERE 1=1", []
    if kategori.strip():
        sql += " AND LOWER(kategori)=LOWER(?)"
        params.append(kategori.strip())
    if kata_kunci.strip():
        sql += " AND (sku LIKE ? OR merek LIKE ? OR model LIKE ? OR spesifikasi LIKE ?)"
        params += [f"%{kata_kunci.strip()}%"] * 4
    rows = []
    for r in con.execute(sql + " ORDER BY kategori, sku", params):
        d = _clean(r)
        d["status_stok"] = _status_stok(r["qty_stok"], r["min_stok"])
        if hanya_menipis and d["status_stok"] == "AMAN":
            continue
        rows.append(d)
    if not rows:
        return _out({"ditemukan": False, "pesan": "Tidak ada komponen yang cocok dengan filter tersebut."})
    return _out({"ditemukan": True, "jumlah": len(rows), "komponen": rows})


@mcp.tool()
@_safe
def status_build(build_id: str = "", status: str = "") -> str:
    """Lihat status build PC. Dengan build_id: detail lengkap satu build (BOM beserta spesifikasi tiap komponen,
    ringkasan burn-in terakhir, dan kondisi bench terakhir). Tanpa build_id: daftar build, bisa difilter status.

    Args:
        build_id: ID build, contoh "B-017" (format "17" atau "b017" juga diterima). Kosongkan untuk daftar build.
        status: Filter daftar build. Pilihan: antri_rakit, dirakit, burn_in, qc, siap_kirim, dikirim, gagal_burnin.
    Returns: JSON detail build atau daftar build.
    """
    con = _conn()
    if build_id.strip():
        bid = _norm_build(build_id)
        row = con.execute("SELECT * FROM build WHERE build_id=?", (bid,)).fetchone() if bid else None
        if not row:
            return _out({"ditemukan": False, "pesan": f"Build '{build_id}' tidak ada di database."})
        b = _clean(row)
        bom = {}
        for slot, col in [("cpu", "sku_cpu"), ("gpu", "sku_gpu"), ("motherboard", "sku_motherboard"), ("ram", "sku_ram"),
                          ("ssd", "sku_ssd"), ("psu", "sku_psu"), ("cooler", "sku_cooler"), ("casing", "sku_casing")]:
            k = con.execute("SELECT sku,model,spesifikasi,socket,tipe_ram,form_factor,daya_maks_w,watt_psu,"
                            "kapasitas_pendingin_w,panjang_mm,maks_gpu_mm FROM komponen WHERE sku=?", (row[col],)).fetchone()
            bom[slot] = _clean(k) if k else {"sku": row[col]}
        run = con.execute("SELECT * FROM burnin_run WHERE build_id=? ORDER BY run_id DESC LIMIT 1", (bid,)).fetchone()
        bench = None
        if row["bench_id"]:
            e = con.execute("SELECT waktu,suhu_c,kelembapan_rh,ionizer_aktif FROM kondisi_bench WHERE bench_id=? "
                            "ORDER BY waktu DESC LIMIT 1", (row["bench_id"],)).fetchone()
            bench = _clean(e) if e else None
        return _out({"ditemukan": True, "build": b, "komponen": bom,
                     "burnin_terakhir": _clean(run) if run else "belum ada burn-in",
                     "kondisi_bench_terakhir": bench})
    sql, params = "SELECT build_id,pelanggan,paket,status,bench_id,teknisi,tanggal_masuk,tenggat FROM build", []
    if status.strip():
        if status.strip() not in STATUS_BUILD:
            return _out({"ditemukan": False, "pesan": f"Status '{status}' tidak dikenal. Pilihan: {', '.join(STATUS_BUILD)}"})
        sql += " WHERE status=?"
        params.append(status.strip())
    rows = [_clean(r) for r in con.execute(sql + " ORDER BY build_id", params)]
    if not rows:
        return _out({"ditemukan": False, "pesan": "Tidak ada build dengan status tersebut."})
    return _out({"ditemukan": True, "jumlah": len(rows), "builds": rows})


@mcp.tool()
@_safe
def telemetri_burnin(build_id: str) -> str:
    """Ambil data burn-in sebuah build: ringkasan run terakhir (suhu CPU/GPU maks & rata-rata, daya puncak vs kapasitas PSU,
    RPM kipas CPU saat beban, throttling, error RAM, hasil tercatat) dan data telemetri tiap 5 menit.

    Args:
        build_id: ID build, contoh "B-017".
    Returns: JSON ringkasan run dan deret telemetri (menit, cpu_temp_c, gpu_temp_c, power_w, fan_cpu_rpm, throttling).
    """
    con = _conn()
    bid = _norm_build(build_id)
    if not bid or not con.execute("SELECT 1 FROM build WHERE build_id=?", (bid,)).fetchone():
        return _out({"ditemukan": False, "pesan": f"Build '{build_id}' tidak ada di database."})
    run = con.execute("SELECT * FROM burnin_run WHERE build_id=? ORDER BY run_id DESC LIMIT 1", (bid,)).fetchone()
    if not run:
        return _out({"ditemukan": False, "build_id": bid,
                     "pesan": f"Build {bid} belum pernah menjalankan burn-in, jadi belum ada data telemetri."})
    tele = [_clean(r) for r in con.execute(
        "SELECT menit,cpu_temp_c,gpu_temp_c,power_w,fan_cpu_rpm,throttling FROM burnin_telemetri "
        "WHERE run_id=? ORDER BY menit", (run["run_id"],))]
    return _out({"ditemukan": True, "ringkasan_run": _clean(run), "interval_menit": 5, "telemetri": tele})


@mcp.tool()
@_safe
def kondisi_ruangan(bench_id: str = "", jam_terakhir: int = 6) -> str:
    """Kondisi lingkungan bench perakitan: suhu ruang, kelembapan (RH), dan status ionizer ESD.

    Args:
        bench_id: Contoh "BENCH-4" (format "4" juga diterima). Kosongkan untuk ringkasan semua bench (BENCH-1 sampai BENCH-6).
        jam_terakhir: Rentang jam ke belakang yang dirangkum (1-48, default 6).
    Returns: JSON berisi pembacaan terakhir, rentang min/maks, jumlah pembacaan RH di bawah 40%, dan jam ionizer mati.
    """
    con = _conn()
    jam = max(1, min(int(jam_terakhir), 48))
    now = _now(con)
    mulai = (now - timedelta(hours=jam)).strftime("%Y-%m-%d %H:%M")
    benches = [f"BENCH-{i}" for i in range(1, 7)]
    if bench_id.strip():
        b = _norm_bench(bench_id)
        if b not in benches:
            return _out({"ditemukan": False, "pesan": f"Bench '{bench_id}' tidak ada. Bench yang tersedia: BENCH-1 sampai BENCH-6."})
        benches = [b]
    hasil = []
    for b in benches:
        rows = [dict(r) for r in con.execute(
            "SELECT waktu,suhu_c,kelembapan_rh,ionizer_aktif FROM kondisi_bench WHERE bench_id=? AND waktu>=? ORDER BY waktu",
            (b, mulai))]
        if not rows:
            hasil.append({"bench_id": b, "pesan": "Tidak ada pembacaan sensor pada rentang waktu ini."})
            continue
        item = {
            "bench_id": b,
            "pembacaan_terakhir": rows[-1],
            "suhu_c_min_maks": [min(r["suhu_c"] for r in rows), max(r["suhu_c"] for r in rows)],
            "rh_min_maks": [min(r["kelembapan_rh"] for r in rows), max(r["kelembapan_rh"] for r in rows)],
            "jumlah_pembacaan": len(rows),
            "pembacaan_rh_di_bawah_40": sum(1 for r in rows if r["kelembapan_rh"] < 40),
            "pembacaan_ionizer_mati": sum(1 for r in rows if not r["ionizer_aktif"]),
        }
        if len(benches) == 1:
            item["riwayat_per_jam"] = rows
        hasil.append(item)
    return _out({"ditemukan": True, "referensi_waktu": now.strftime("%Y-%m-%d %H:%M"), "rentang_jam": jam, "bench": hasil})


if __name__ == "__main__":
    mcp.run(transport="stdio")
