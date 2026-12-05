"""Konfigurasi terpusat Benchmate. Semua nilai bisa di-override lewat file .env."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

# --- Data ---
DB_PATH = Path(os.getenv("BENCHMATE_DB_PATH", ROOT / "data" / "benchmate.db"))
DOCS_DIR = ROOT / "data" / "docs"
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", ROOT / "chroma_db"))
COLLECTION = "benchmate_docs"

# --- LLM (Groq, OpenAI-compatible endpoint) ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

# --- Embedding & RAG ---
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-small")
RAG_TOP_K = int(os.getenv("RAG_TOP_K", "4"))
RAG_MIN_SCORE = float(os.getenv("RAG_MIN_SCORE", "0.80"))

# --- Agent ---
MAX_TOOL_STEPS = int(os.getenv("MAX_TOOL_STEPS", "6"))
MAX_QUESTION_CHARS = 1000

# --- Branding ---
APP_NAME = "Benchmate"
APP_TAGLINE = "Asisten bench perakitan PC."
WORKSHOP_NAME = "Benchmate Build Lab"
