
import re
import time
from collections import Counter
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from search_engine import SearchEngine
from bm25_engine import BM25Engine
from hybrid_engine import HybridSearchEngine

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "documents.json"

app = Flask(__name__)

print("Starting SearchIQ...")

tfidf_engine = SearchEngine(str(DATA_FILE))
bm25_engine = BM25Engine(str(DATA_FILE))
hybrid_engine = HybridSearchEngine(bm25_engine, tfidf_engine)

engines = {
    "bm25": bm25_engine,
    "tfidf": tfidf_engine,
    "hybrid": hybrid_engine
}

documents = tfidf_engine.documents
documents_by_id = {doc["id"]: doc for doc in documents}

STOP_WORDS = {
    "about", "after", "again", "also", "been", "could",
    "from", "have", "into", "just", "more", "some",
    "such", "than", "that", "their", "them", "there",
    "these", "they", "this", "those", "very", "were",
    "what", "when", "where", "which", "while", "with",
    "would", "your"
}

word_counts = Counter()

for doc in documents:
    words = re.findall(
        r"[a-zA-Z]{4,}",
        doc.get("content", "").lower()
    )
    word_counts.update(
        word for word in words if word not in STOP_WORDS
    )

popular_terms = [
    word for word, count in word_counts.most_common(3000)
    if count >= 3
]


def display_title(doc):
    title = doc.get("title", "")

    if title and not re.fullmatch(r"Document \d+", title):
        return title

    lines = [
        " ".join(line.split())
        for line in doc.get("content", "").splitlines()
        if line.strip()
    ]

    for line in lines:
        if len(line) >= 20:
            return line[:90] + ("..." if len(line) > 90 else "")

    return f"Document {doc['id']}"


def make_snippet(content, query, length=240):
    text = re.sub(r"\s+", " ", content).strip()

    if not text:
        return ""

    terms = re.findall(r"\w+", query.lower())
    lower_text = text.lower()

    positions = [
        lower_text.find(term)
        for term in terms
        if lower_text.find(term) >= 0
    ]

    start = max(0, min(positions) - 60) if positions else 0
    end = min(len(text), start + length)

    snippet = text[start:end]

    if start > 0:
        snippet = "..." + snippet

    if end < len(text):
        snippet += "..."

    return snippet


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/search")
def search():
    query = request.args.get("q", "").strip()[:200]
    algorithm = request.args.get("algorithm", "hybrid").lower()

    if algorithm not in engines:
        return jsonify({"error": "Invalid algorithm"}), 400

    try:
        page = max(1, int(request.args.get("page", 1)))
    except ValueError:
        page = 1

    if not query:
        return jsonify({
            "query": "",
            "algorithm": algorithm,
            "results": [],
            "total": 0,
            "page": 1,
            "pages": 0,
            "time_ms": 0
        })

    start = time.perf_counter()

    ranked = engines[algorithm].search(query, top_k=50)

    per_page = 10
    total = len(ranked)
    pages = (total + per_page - 1) // per_page

    start_index = (page - 1) * per_page
    selected = ranked[start_index:start_index + per_page]

    results = [
        {
            "id": doc["id"],
            "title": display_title(doc),
            "category": doc.get("category", "General"),
            "snippet": make_snippet(
                doc.get("content", ""), query
            ),
            "score": doc["score"]
        }
        for doc in selected
    ]

    elapsed = (time.perf_counter() - start) * 1000

    return jsonify({
        "query": query,
        "algorithm": algorithm,
        "results": results,
        "total": total,
        "page": page,
        "pages": pages,
        "time_ms": round(elapsed, 2)
    })


@app.route("/api/document/<int:document_id>")
def get_document(document_id):
    doc = documents_by_id.get(document_id)

    if doc is None:
        return jsonify({"error": "Document not found"}), 404

    return jsonify({
        "id": doc["id"],
        "title": display_title(doc),
        "category": doc.get("category", "General"),
        "content": doc.get("content", "")
    })


@app.route("/api/suggestions")
def suggestions():
    query = request.args.get("q", "").strip().lower()[:80]

    if len(query) < 2:
        return jsonify([])

    matches = [
        word for word in popular_terms
        if word.startswith(query)
    ]

    return jsonify(matches[:6])


@app.route("/api/stats")
def stats():
    categories = {
        doc.get("category", "General")
        for doc in documents
    }

    return jsonify({
        "documents": len(documents),
        "categories": len(categories),
        "algorithms": list(engines.keys())
    })


if __name__ == "__main__":
    app.run(debug=True)
