"""
StudyShare RAG AI Assistant - local demo mode.

This runs WITHOUT any AWS account or API key so you can learn the RAG flow:
  documents -> chunks -> retrieval -> answer with citations

The AWS version (Amazon Bedrock Knowledge Bases) is in bedrock_rag.py and
uses the same idea, except AWS does chunking, embeddings, vector search,
and answer generation for you.

Run:  python3 app.py
Open: http://localhost:8000
"""

import json
import math
import os
import re
from collections import Counter
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "what", "which", "who",
    "how", "why", "when", "where", "do", "does", "did", "in", "on", "of",
    "to", "for", "and", "or", "with", "me", "my", "i", "you", "it", "this",
    "that", "tell", "explain", "please", "kya", "hai", "hota", "hoti",
    "kaise", "kyu", "batao", "samjhao",
}


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 1]


def load_chunks(docs_dir=DOCS_DIR):
    """Split every .md/.txt document into paragraph chunks."""
    chunks = []
    for path in sorted(Path(docs_dir).glob("*")):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8")
        for para in re.split(r"\n\s*\n", text):
            para = para.strip().lstrip("#").strip()
            if len(para) < 40:  # skip headings / tiny fragments
                continue
            chunks.append({"source": path.name, "text": para})
    return chunks


class Retriever:
    """Tiny TF-IDF retriever - the local stand-in for a vector store."""

    def __init__(self, chunks):
        self.chunks = chunks
        self.doc_freq = Counter()
        self.chunk_tokens = []
        for chunk in chunks:
            tokens = tokenize(chunk["text"])
            self.chunk_tokens.append(Counter(tokens))
            self.doc_freq.update(set(tokens))
        self.total = max(len(chunks), 1)

    def _idf(self, term):
        return math.log((self.total + 1) / (self.doc_freq.get(term, 0) + 1)) + 1

    def search(self, question, top_k=3):
        q_tokens = Counter(tokenize(question))
        if not q_tokens:
            return []
        scored = []
        for i, chunk in enumerate(self.chunks):
            score = 0.0
            for term, q_count in q_tokens.items():
                if term in self.chunk_tokens[i]:
                    tf = 1 + math.log(self.chunk_tokens[i][term])
                    score += q_count * tf * self._idf(term)
            if score > 0:
                scored.append((score, chunk))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [
            {"source": c["source"], "text": c["text"], "score": round(s, 2)}
            for s, c in scored[:top_k]
        ]


RETRIEVER = Retriever(load_chunks())


def answer(question):
    """Retrieve relevant chunks and build a grounded answer with citations."""
    results = RETRIEVER.search(question, top_k=3)
    if not results:
        return {
            "answer": (
                "Mujhe iska answer diye gaye notes me nahi mila. "
                "Main guess nahi karunga - notes me ye topic add karke phir pucho."
            ),
            "citations": [],
        }
    # Local mode is extractive: answer = best matching chunk(s).
    # In AWS mode, Bedrock's foundation model rewrites this into a natural answer.
    best = results[0]
    text = best["text"]
    if len(results) > 1 and results[1]["score"] > 0.6 * best["score"]:
        text += "\n\n" + results[1]["text"]
    return {
        "answer": text,
        "citations": [
            {"source": r["source"], "score": r["score"]} for r in results
        ],
    }


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in {"/", "/index.html"}:
            html = (BASE_DIR / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html)
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path != "/api/ask":
            self.send_response(404)
            self.end_headers()
            return
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        question = str(payload.get("question", "")).strip()
        body = json.dumps(answer(question)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"Loaded {len(RETRIEVER.chunks)} chunks from {DOCS_DIR}")
    print(f"Open http://localhost:{port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
