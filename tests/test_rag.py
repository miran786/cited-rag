import json

import pytest
from fastapi.testclient import TestClient

from rag.answer import NO_ANSWER, answer
from rag.bm25 import BM25
from rag.ingest import Chunk, split_text
from rag.retriever import Retriever

CHUNKS = [
    Chunk("a.md#0", "a.md", "DermaScan uses EfficientNet with a variational autoencoder."),
    Chunk("b.md#0", "b.md", "StealthGuard is an Android VPN built on the OpenVPN protocol."),
    Chunk("c.md#0", "c.md", "The marksheet reader uses EasyOCR with a Tesseract fallback."),
]


def fake_llm(reply: dict):
    return lambda system, user, schema: json.dumps(reply)


@pytest.fixture
def r():
    return Retriever(CHUNKS, use_dense=False)


def test_split_respects_size_and_overlap():
    text = "\n\n".join(f"Paragraph {i}. " + "word " * 60 for i in range(10))
    chunks = split_text(text, max_chars=400, overlap=50)
    assert len(chunks) > 1
    assert all(len(c) <= 400 + 50 + 2 for c in chunks)
    assert chunks[0][-50:] in chunks[1]


def test_bm25_ranks_matching_doc_first():
    s = BM25([c.text for c in CHUNKS]).scores("which VPN protocol")
    assert s.argmax() == 1


def test_retriever_bm25_only(r):
    assert r.search("OCR engine for marksheets", k=1)[0].chunk.id == "c.md#0"


def test_answer_keeps_valid_citations(r):
    res = answer("Which VPN protocol?", r, generate=fake_llm(
        {"answerable": True, "answer": "OpenVPN", "citations": ["b.md#0"]}))
    assert res.answerable and res.citations[0].source == "b.md"


def test_answer_drops_invented_citations_and_refuses(r):
    res = answer("Which VPN protocol?", r, generate=fake_llm(
        {"answerable": True, "answer": "WireGuard", "citations": ["made-up#9"]}))
    assert not res.answerable and res.answer == NO_ANSWER
    assert res.dropped_citations == ["made-up#9"]


def test_answer_handles_malformed_json(r):
    res = answer("Which VPN protocol?", r, generate=lambda *a: "not json")
    assert not res.answerable


def test_api_ask(monkeypatch):
    import app as app_module
    monkeypatch.setattr(app_module, "_retriever", Retriever(CHUNKS, use_dense=False))
    monkeypatch.setattr("rag.answer.llm.generate_json", lambda *a: json.dumps(
        {"answerable": True, "answer": "EasyOCR", "citations": ["c.md#0"]}))
    client = TestClient(app_module.app)
    resp = client.post("/ask", json={"question": "Which OCR engine does the marksheet reader use?"})
    assert resp.status_code == 200
    assert resp.json()["citations"][0]["id"] == "c.md#0"
    assert client.post("/ask", json={"question": "x"}).status_code == 422
