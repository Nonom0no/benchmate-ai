"""Pembungkus model embedding (sentence-transformers). Model dimuat sekali (lazy)."""
from functools import lru_cache

import config


@lru_cache(maxsize=1)
def _model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(config.EMBEDDING_MODEL)


def _is_e5() -> bool:
    return "e5" in config.EMBEDDING_MODEL.lower()


def embed_documents(texts: list[str]) -> list[list[float]]:
    m = _model()
    if _is_e5():  # keluarga E5 wajib memakai prefix "passage: " / "query: "
        vecs = m.encode([f"passage: {t}" for t in texts], normalize_embeddings=True, show_progress_bar=False)
    elif hasattr(m, "encode_document"):  # model dengan prompt bawaan (mis. EmbeddingGemma)
        vecs = m.encode_document(texts, normalize_embeddings=True, show_progress_bar=False)
    else:
        vecs = m.encode(texts, normalize_embeddings=True, show_progress_bar=False)
    return [v.tolist() for v in vecs]


def embed_query(text: str) -> list[float]:
    m = _model()
    if _is_e5():
        v = m.encode(f"query: {text}", normalize_embeddings=True, show_progress_bar=False)
    elif hasattr(m, "encode_query"):
        v = m.encode_query(text, normalize_embeddings=True, show_progress_bar=False)
    else:
        v = m.encode(text, normalize_embeddings=True, show_progress_bar=False)
    return v.tolist()
