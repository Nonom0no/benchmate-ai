"""Pencarian dokumen (RAG). Dipanggil sebagai tool `search_docs` oleh agent."""
import chromadb

import config
from rag import embedder


def _collection():
    client = chromadb.PersistentClient(path=str(config.CHROMA_DIR))
    return client.get_collection(config.COLLECTION)


def search_docs(query: str, top_k: int | None = None) -> dict:
    """Cari bagian dokumen SOP yang relevan.

    Mengembalikan {"ditemukan": bool, "hasil": [...]} atau pesan jelas bila tidak ada
    bagian yang cukup relevan (skor di bawah RAG_MIN_SCORE) atau index belum dibuat.
    """
    query = (query or "").strip()
    if not query:
        return {"ditemukan": False, "pesan": "Query pencarian kosong."}
    k = max(1, min(int(top_k or config.RAG_TOP_K), 8))
    try:
        col = _collection()
    except Exception:
        return {"ditemukan": False, "error": "Index dokumen belum dibuat. Jalankan: python -m rag.ingest"}
    dibuat_dengan = (col.metadata or {}).get("embedding_model")
    if dibuat_dengan and dibuat_dengan != config.EMBEDDING_MODEL:
        return {"ditemukan": False, "error": f"Index dibuat dengan model '{dibuat_dengan}' tetapi EMBEDDING_MODEL saat ini "
                                             f"'{config.EMBEDDING_MODEL}'. Jalankan ulang: python -m rag.ingest"}
    res = col.query(query_embeddings=[embedder.embed_query(query)], n_results=k,
                    include=["documents", "metadatas", "distances"])
    kandidat = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        kandidat.append({"sumber": meta["sumber"], "dokumen": meta["dokumen"], "bagian": meta["bagian"],
                         "skor": round(1 - dist, 3), "teks": doc})
    hasil = [h for h in kandidat if h["skor"] >= config.RAG_MIN_SCORE]
    if not hasil:
        terbaik = kandidat[0]["skor"] if kandidat else None
        return {"ditemukan": False, "skor_tertinggi": terbaik, "ambang": config.RAG_MIN_SCORE,
                "pesan": "Tidak ada bagian dokumen yang cukup relevan dengan pertanyaan ini."}
    return {"ditemukan": True, "hasil": hasil}
