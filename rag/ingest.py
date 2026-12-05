"""Ingest dokumen SOP (markdown) ke ChromaDB.

Jalankan dari root proyek:  python -m rag.ingest
Dokumen dipecah per bagian (heading "##"); tiap chunk membawa metadata sumber dan nama bagian,
sehingga jawaban bisa menyebut dokumen dan bagian yang dirujuk.
"""
import re
import sys
from pathlib import Path

import chromadb

import config
from rag import embedder

MAX_CHARS = 1400


def _split_long(text: str) -> list[str]:
    """Pecah bagian yang terlalu panjang berdasarkan paragraf/baris."""
    if len(text) <= MAX_CHARS:
        return [text]
    parts, cur = [], ""
    for line in text.split("\n"):
        if len(cur) + len(line) + 1 > MAX_CHARS and cur:
            parts.append(cur.strip())
            cur = ""
        cur += line + "\n"
    if cur.strip():
        parts.append(cur.strip())
    return parts


def load_chunks(docs_dir: Path = config.DOCS_DIR) -> list[dict]:
    chunks = []
    for path in sorted(docs_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", text, re.M)
        judul = m.group(1).strip() if m else path.stem
        sections = re.split(r"^##\s+", text, flags=re.M)
        intro, bagian = sections[0], sections[1:]
        intro = re.sub(r"^#\s+.+$", "", intro, flags=re.M).strip()
        if intro:
            bagian.insert(0, "Ringkasan\n" + intro)
        for sec in bagian:
            nama, _, isi = sec.partition("\n")
            nama, isi = nama.strip(), isi.strip()
            if not isi:
                continue
            for i, potongan in enumerate(_split_long(isi)):
                label = nama if i == 0 else f"{nama} (lanjutan {i})"
                chunks.append({
                    "id": f"{path.stem}::{len(chunks)}",
                    "text": f"{judul} - {label}\n{potongan}",
                    "meta": {"sumber": path.name, "dokumen": judul, "bagian": label},
                })
    return chunks


def main() -> int:
    chunks = load_chunks()
    if not chunks:
        print(f"Tidak ada dokumen .md di {config.DOCS_DIR}")
        return 1
    print(f"{len(chunks)} chunk dari {len({c['meta']['sumber'] for c in chunks})} dokumen. Model: {config.EMBEDDING_MODEL}")
    print("Membuat embedding (run pertama akan mengunduh model, mohon tunggu)...")
    vectors = embedder.embed_documents([c["text"] for c in chunks])

    client = chromadb.PersistentClient(path=str(config.CHROMA_DIR))
    try:
        client.delete_collection(config.COLLECTION)
    except Exception:
        pass
    col = client.create_collection(
        config.COLLECTION, metadata={"hnsw:space": "cosine", "embedding_model": config.EMBEDDING_MODEL})
    col.add(ids=[c["id"] for c in chunks], documents=[c["text"] for c in chunks],
            metadatas=[c["meta"] for c in chunks], embeddings=vectors)
    print(f"Selesai. Index tersimpan di {config.CHROMA_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
