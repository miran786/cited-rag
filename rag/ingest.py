"""Load documents from a folder and split them into overlapping chunks."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

SUPPORTED = {".md", ".txt", ".pdf"}


@dataclass(frozen=True)
class Chunk:
    id: str        # e.g. "DermaScan_AI.md#3"
    source: str    # file name
    text: str


def read_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        return "\n\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    return path.read_text(encoding="utf-8", errors="replace")


def split_text(text: str, max_chars: int = 900, overlap: int = 150) -> list[str]:
    """Pack paragraphs into chunks of at most max_chars; long paragraphs are cut
    on sentence boundaries. Each chunk starts with the tail of the previous one
    so a fact that straddles a boundary is still retrievable."""
    text = re.sub(r"\r\n?", "\n", text)
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    pieces: list[str] = []
    for p in paras:
        if len(p) <= max_chars:
            pieces.append(p)
            continue
        buf = ""
        for sent in re.split(r"(?<=[.!?])\s+", p):
            while len(sent) > max_chars:            # a single huge "sentence"
                pieces.append(sent[:max_chars])
                sent = sent[max_chars:]
            if len(buf) + len(sent) + 1 > max_chars and buf:
                pieces.append(buf)
                buf = ""
            buf = f"{buf} {sent}".strip()
        if buf:
            pieces.append(buf)

    chunks: list[str] = []
    cur = ""
    for piece in pieces:
        if cur and len(cur) + len(piece) + 2 > max_chars:
            chunks.append(cur)
            tail = cur[-overlap:] if overlap else ""
            cur = f"{tail}\n\n{piece}" if tail else piece
        else:
            cur = f"{cur}\n\n{piece}" if cur else piece
    if cur:
        chunks.append(cur)
    return chunks


def load_corpus(folder: str | Path, max_chars: int = 900, overlap: int = 150) -> list[Chunk]:
    folder = Path(folder)
    out: list[Chunk] = []
    for path in sorted(folder.rglob("*")):
        if path.suffix.lower() not in SUPPORTED or not path.is_file():
            continue
        rel = str(path.relative_to(folder))
        for i, text in enumerate(split_text(read_file(path), max_chars, overlap)):
            out.append(Chunk(id=f"{rel}#{i}", source=rel, text=text))
    return out
