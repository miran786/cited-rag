"""Thin client for the Gemini REST API: embeddings and JSON-mode generation.
Uses only the standard library so the service has no SDK dependency."""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request

BASE = "https://generativelanguage.googleapis.com/v1beta/models"
EMBED_MODEL = os.environ.get("RAG_EMBED_MODEL", "gemini-embedding-001")
CHAT_MODEL = os.environ.get("RAG_CHAT_MODEL", "gemini-2.5-flash")


class LLMError(RuntimeError):
    pass


def api_key() -> str | None:
    return os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")


def _post(url: str, body: dict, retries: int = 3) -> dict:
    key = api_key()
    if not key:
        raise LLMError("GEMINI_API_KEY is not set")
    data = json.dumps(body).encode()
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers={
            "Content-Type": "application/json", "x-goog-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise LLMError(f"Gemini HTTP {e.code}: {e.read()[:300]!r}") from None
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise LLMError(f"network error: {e}") from None
    raise LLMError("unreachable")


def embed(texts: list[str], task: str = "RETRIEVAL_DOCUMENT", batch: int = 50) -> list[list[float]]:
    out: list[list[float]] = []
    url = f"{BASE}/{EMBED_MODEL}:batchEmbedContents"
    for i in range(0, len(texts), batch):
        reqs = [{"model": f"models/{EMBED_MODEL}", "content": {"parts": [{"text": t}]},
                 "taskType": task} for t in texts[i:i + batch]]
        resp = _post(url, {"requests": reqs})
        out.extend(e["values"] for e in resp["embeddings"])
    return out


def generate_json(system: str, user: str, schema: dict) -> str:
    resp = _post(f"{BASE}/{CHAT_MODEL}:generateContent", {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"temperature": 0.1, "responseMimeType": "application/json",
                             "responseSchema": schema},
    })
    try:
        return resp["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        raise LLMError(f"unexpected Gemini response: {str(resp)[:300]}") from None
