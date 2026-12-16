"""Versioned prompt loader and content-hash cache key generator."""
from __future__ import annotations

import hashlib
from pathlib import Path

PROMPT_VERSION = "v1"
_PROMPT_DIR = Path(__file__).parent
_PROJECT_ROOT = Path(__file__).resolve().parents[3]
_RAG_PROMPT_DIR = _PROJECT_ROOT / "Briefly_RAG" / "briefly_ai" / "prompts"


def load_prompt(name: str) -> str:
    filename = f"{name}_{PROMPT_VERSION}.txt"
    path = _PROMPT_DIR / filename
    if not path.is_file():
        path = _RAG_PROMPT_DIR / filename
    return path.read_text(encoding="utf-8")


def content_cache_key(text: str, prompt_name: str, model: str) -> str:
    payload = f"{PROMPT_VERSION}|{prompt_name}|{model}|{text}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()
