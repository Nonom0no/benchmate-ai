"""Kalibrasi RAG_MIN_SCORE: tampilkan skor kemiripan untuk pertanyaan relevan vs tidak relevan.

Jalankan (setelah python -m rag.ingest):  python scripts/check_rag.py
Pilih RAG_MIN_SCORE di antara skor tertinggi pertanyaan TIDAK relevan dan skor terendah pertanyaan relevan.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import config  # noqa: E402
from rag import embedder  # noqa: E402
from rag.search import _collection  # noqa: E402

RELEVAN = [
    "Berapa batas suhu GPU untuk lulus burn-in?",
    "Bagaimana cara menghitung power budget PSU?",
    "Berapa kelembapan bench yang aman untuk ESD?",
    "Apakah RAM DDR4 bisa dipasang di motherboard AM5?",
    "Layar kosong setelah rakit, apa yang harus dicek?",
    "Berapa lama garansi rakitan?",
]
TIDAK_RELEVAN = [
    "Berapa voltase aman untuk overclock i7-13700K?",
    "Bagaimana prosedur memasang custom water loop?",
    "Resep nasi goreng yang enak",
    "Siapa presiden pertama Indonesia?",
]


def top_skor(q: str):
    col = _collection()
    r = col.query(query_embeddings=[embedder.embed_query(q)], n_results=1, include=["metadatas", "distances"])
    return round(1 - r["distances"][0][0], 3), r["metadatas"][0][0]["bagian"]


if __name__ == "__main__":
    print(f"Model: {config.EMBEDDING_MODEL} | RAG_MIN_SCORE saat ini: {config.RAG_MIN_SCORE}\n")
    for judul, daftar in (("RELEVAN (harus di atas ambang)", RELEVAN), ("TIDAK RELEVAN (harus di bawah ambang)", TIDAK_RELEVAN)):
        print(f"== {judul}")
        for q in daftar:
            s, bagian = top_skor(q)
            print(f"  {s:.3f}  {q}   -> {bagian}")
        print()
