"""FastAPI service: POST /ask returns a cited answer, GET /search shows raw retrieval."""
from __future__ import annotations

import os
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from rag import llm
from rag.answer import Answer, answer
from rag.ingest import load_corpus
from rag.retriever import Retriever

DOCS = os.environ.get("RAG_DOCS", "docs")
app = FastAPI(title="Cited RAG", version="1.0")
_retriever: Retriever | None = None


def retriever() -> Retriever:
    global _retriever
    if _retriever is None:
        _retriever = Retriever(load_corpus(DOCS))
    return _retriever


class AskIn(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    k: int = Field(default=5, ge=1, le=10)


@app.get("/health")
def health() -> dict:
    r = retriever()
    return {"chunks": len(r.chunks), "dense": r.matrix is not None}


@app.get("/search")
def search(q: str, k: int = 5) -> list[dict]:
    return [{"id": h.chunk.id, "score": round(h.score, 4), "bm25_rank": h.bm25_rank,
             "dense_rank": h.dense_rank, "snippet": h.chunk.text[:200]} for h in retriever().search(q, k)]


@app.post("/ask", response_model=Answer)
def ask(body: AskIn) -> Answer:
    t0 = time.perf_counter()
    try:
        res = answer(body.question, retriever(), k=body.k)
    except llm.LLMError as e:
        raise HTTPException(status_code=503, detail=str(e))
    app.state.last_latency_ms = round((time.perf_counter() - t0) * 1000)
    return res
