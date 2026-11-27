"""Hybrid retrieval: BM25 keyword scores + dense embedding similarity, merged
with Reciprocal Rank Fusion. Falls back to BM25 alone when no API key is set.
Embeddings are cached on disk by chunk hash, so re-indexing only embeds new text."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from . import llm
from .bm25 import BM25
from .ingest import Chunk


@dataclass
class Hit:
    chunk: Chunk
    score: float
    bm25_rank: int | None
    dense_rank: int | None


def _hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


class Retriever:
    def __init__(self, chunks: list[Chunk], cache_dir: str | Path = ".index", use_dense: bool | None = None):
        if not chunks:
            raise ValueError("no chunks to index")
        self.chunks = chunks
        self.bm25 = BM25([c.text for c in chunks])
        self.use_dense = bool(llm.api_key()) if use_dense is None else use_dense
        self.matrix: np.ndarray | None = None
        if self.use_dense:
            self.matrix = self._load_embeddings(Path(cache_dir))

    def _load_embeddings(self, cache_dir: Path) -> np.ndarray:
        cache_dir.mkdir(parents=True, exist_ok=True)
        path = cache_dir / f"{llm.EMBED_MODEL}.json"
        cache: dict[str, list[float]] = json.loads(path.read_text()) if path.exists() else {}
        hashes = [_hash(c.text) for c in self.chunks]
        missing = [i for i, h in enumerate(hashes) if h not in cache]
        if missing:
            vecs = llm.embed([self.chunks[i].text for i in missing], task="RETRIEVAL_DOCUMENT")
            for i, v in zip(missing, vecs):
                cache[hashes[i]] = v
            path.write_text(json.dumps(cache))
        m = np.array([cache[h] for h in hashes], dtype=np.float32)
        return m / np.linalg.norm(m, axis=1, keepdims=True).clip(min=1e-9)

    def search(self, query: str, k: int = 5, rrf_k: int = 60) -> list[Hit]:
        bm = self.bm25.scores(query)
        bm_order = [i for i in np.argsort(-bm) if bm[i] > 0]
        bm_rank = {int(i): r for r, i in enumerate(bm_order)}

        dense_rank: dict[int, int] = {}
        if self.matrix is not None:
            q = np.array(llm.embed([query], task="RETRIEVAL_QUERY")[0], dtype=np.float32)
            q /= max(np.linalg.norm(q), 1e-9)
            sims = self.matrix @ q
            dense_rank = {int(i): r for r, i in enumerate(np.argsort(-sims))}

        fused: dict[int, float] = {}
        for ranks in (bm_rank, dense_rank):
            for i, r in ranks.items():
                fused[i] = fused.get(i, 0.0) + 1.0 / (rrf_k + r + 1)
        top = sorted(fused, key=lambda i: -fused[i])[:k]
        return [Hit(self.chunks[i], fused[i], bm_rank.get(i), dense_rank.get(i)) for i in top]
