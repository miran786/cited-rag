"""Evaluation harness.

Retrieval (always runs, no API key needed for BM25):
  hit@k   - the expected source file is among the top-k chunks
  MRR     - mean reciprocal rank of the first chunk from the expected source
Answering (only with GEMINI_API_KEY, or --llm):
  answer accuracy  - answer mentions every expected keyword
  citation accuracy - at least one citation points to the expected source
  refusal accuracy - out-of-scope / injection questions are refused
  latency p50/p95

Usage: python -m eval.run_eval [--k 5] [--llm] [--min-hit 0.8]
Exits non-zero when hit@k falls below --min-hit, so it works as a regression check.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from pathlib import Path

from rag import llm
from rag.answer import answer
from rag.ingest import load_corpus
from rag.retriever import Retriever

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--llm", action="store_true", help="also grade generated answers")
    ap.add_argument("--min-hit", type=float, default=0.8)
    ap.add_argument("--bm25-only", action="store_true")
    a = ap.parse_args()

    qs = [json.loads(l) for l in (ROOT / "eval/questions.jsonl").read_text().splitlines() if l.strip()]
    r = Retriever(load_corpus(ROOT / "docs"), cache_dir=ROOT / ".index",
                  use_dense=False if a.bm25_only else None)
    mode = "hybrid (BM25 + embeddings)" if r.matrix is not None else "BM25 only"
    print(f"{len(r.chunks)} chunks, retrieval: {mode}\n")

    in_scope = [q for q in qs if q["source"]]
    hits, rr = 0, []
    for q in in_scope:
        sources = [h.chunk.source for h in r.search(q["q"], k=a.k)]
        rank = next((i for i, s in enumerate(sources) if s == q["source"]), None)
        hits += rank is not None
        rr.append(0 if rank is None else 1 / (rank + 1))
        print(f"{'HIT ' if rank is not None else 'MISS'} rank={rank}  {q['q']}")
    hit_rate = hits / len(in_scope)
    print(f"\nhit@{a.k}: {hit_rate:.2f}   MRR: {statistics.mean(rr):.2f}")

    if a.llm or llm.api_key():
        ok_ans = ok_cit = ok_ref = 0
        lat = []
        for q in qs:
            t0 = time.perf_counter()
            res = answer(q["q"], r, k=a.k)
            lat.append((time.perf_counter() - t0) * 1000)
            if q["source"]:
                text = res.answer.lower()
                ok_ans += res.answerable and all(w in text for w in q["expect"])
                ok_cit += any(c.source == q["source"] for c in res.citations)
            else:
                ok_ref += not res.answerable
        n_out = len(qs) - len(in_scope)
        lat.sort()
        print(f"answer accuracy: {ok_ans}/{len(in_scope)}   citation accuracy: {ok_cit}/{len(in_scope)}   "
              f"refusals: {ok_ref}/{n_out}")
        print(f"latency p50 {lat[len(lat)//2]:.0f} ms   p95 {lat[int(len(lat)*0.95)-1]:.0f} ms")
    else:
        print("(no GEMINI_API_KEY: answer grading skipped)")

    return 0 if hit_rate >= a.min_hit else 1


if __name__ == "__main__":
    sys.exit(main())
