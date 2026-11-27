# Cited RAG

A small retrieval-augmented generation (RAG) service that answers questions about a folder of documents and **cites the passages it used**. If the documents don't contain the answer, it says so instead of guessing.

The sample corpus in `docs/` is the READMEs of my own projects, so you can ask things like *"Which OCR engines does the marksheet reader use?"*.

## How it works

```
docs/*.md|txt|pdf ──► chunking (paragraph-aware, overlapping)
                          │
            ┌─────────────┴─────────────┐
       BM25 keyword index        Gemini embeddings (cached on disk)
            └──────► Reciprocal Rank Fusion ◄──┘
                          │ top-k passages
                          ▼
     Gemini (JSON mode + schema): {answerable, answer, citations[]}
                          │
            validation: pydantic schema, citations must be retrieved ids,
            an "answerable" answer with no valid citation is refused
                          ▼
                 FastAPI  POST /ask  →  answer + cited sources
```

- **Hybrid retrieval**: BM25 (implemented in NumPy) catches exact terms like library names; dense embeddings catch paraphrases. The two rankings are merged with Reciprocal Rank Fusion. Without an API key it falls back to BM25 alone.
- **Grounding and safety**: passages are wrapped as untrusted data and the model is told to ignore instructions inside them (prompt-injection guard). Citations to passages that were not retrieved are dropped, and an uncited answer is treated as a hallucination and refused.
- **Embedding cache**: vectors are stored by chunk hash, so re-indexing only embeds changed text.

## Run

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export GEMINI_API_KEY=...            # free key from Google AI Studio
.venv/bin/uvicorn app:app --reload
curl -s localhost:8000/ask -H 'content-type: application/json' \
  -d '{"question": "Which OCR engines does the marksheet reader use?"}'
```

`GET /search?q=...` shows the raw fused ranking (BM25 rank, dense rank, score) for debugging retrieval.

## Evaluate

```bash
.venv/bin/python -m eval.run_eval          # hit@k and MRR; answer grading too when a key is set
.venv/bin/python -m pytest -q              # unit + API tests (the LLM is faked)
```

`eval/questions.jsonl` holds questions with the source file that should be retrieved and keywords the answer should contain, plus out-of-scope and prompt-injection questions that must be refused. The script reports hit@k, MRR, answer accuracy, citation accuracy, refusal rate and latency, and exits non-zero when hit@k drops below a threshold, so it works as a regression check.

Results on the sample corpus (72 chunks, 11 in-scope questions): BM25-only **hit@5 = 1.00, MRR = 1.00**.

## Layout

| File | What it does |
|---|---|
| `rag/ingest.py` | load .md/.txt/.pdf, paragraph-aware overlapping chunks |
| `rag/bm25.py` | Okapi BM25 in NumPy |
| `rag/llm.py` | Gemini REST client (embeddings, JSON-mode generation, retries) |
| `rag/retriever.py` | hybrid retrieval with RRF and an on-disk embedding cache |
| `rag/answer.py` | grounded prompt, schema validation, citation checks |
| `app.py` | FastAPI service |
| `eval/run_eval.py` | evaluation harness |
| `tests/` | pytest suite |
