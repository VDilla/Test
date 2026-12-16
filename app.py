"""Streamlit Community Cloud entry point for the split Briefly application."""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Keep the four source bundles separate while making their modules importable.
# The order is intentional: frontend, backend, NLP processing, then RAG.
BUNDLE_DIRS = [
    ROOT / "Briefly_Frontend",
    ROOT / "Briefly_Backend",
    ROOT / "Briefly_NLP_Processing",
    ROOT / "Briefly_RAG",
]
sys.path[:0] = [str(directory) for directory in BUNDLE_DIRS]

runpy.run_path(str(ROOT / "Briefly_Frontend" / "app.py"), run_name="__main__")
