"""Shared Week 6 settings. No Groq request happens at import time."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUTPUTS = ROOT / "outputs"


def get_llm():
    """Build a current Groq chat model (used only by the optional Groq programs)."""
    load_dotenv(ROOT / ".env", override=False)
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "paste_your_key_here":
        raise RuntimeError(
            "GROQ_API_KEY is missing. Copy .env.example to .env and paste your own key. "
            "The offline programs (my_email_graph.py and my_document_graph.py) need no key."
        )
    model_id = os.environ.get("GROQ_MODEL", "qwen/qwen3.8-27b").strip()
    if not model_id:
        raise RuntimeError("GROQ_MODEL is empty in .env")
    from langchain_groq import ChatGroq

    # No automatic retries, and short replies: keeps within Groq's per-minute limits.
    return ChatGroq(model=model_id, temperature=0, timeout=45, max_retries=0, max_tokens=400)


def readable_error(exc: Exception) -> str:
    message = str(exc)
    if "429" in message or "rate_limit" in message.lower():
        return (f"{message}\nGroq rate limit (429): stop and inspect your account limits. "
                "Waiting may reset a short rate window; it does not add credits. "
                "Do not run a retry loop.")
    if "model_not_found" in message or "404" in message:
        return (f"{message}\nGroq model unavailable. Check console.groq.com/docs/models "
                "and update GROQ_MODEL with a model your account can access.")
    return message
