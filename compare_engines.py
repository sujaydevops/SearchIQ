
from search_engine import SearchEngine
from bm25_engine import BM25Engine

tests = [
    ("computer graphics rendering", "comp.graphics"),
    ("windows operating system", "comp.os.ms-windows.misc"),
    ("computer hardware IBM", "comp.sys.ibm.pc.hardware"),
    ("macintosh computer hardware", "comp.sys.mac.hardware"),
    ("motorcycle engine riding", "rec.motorcycles"),
    ("baseball players games", "rec.sport.baseball"),
    ("hockey players teams", "rec.sport.hockey"),
    ("space exploration NASA", "sci.space"),
    ("medical research treatment", "sci.med"),
    ("electronics circuits", "sci.electronics")
]

tfidf = SearchEngine("documents.json")
bm25 = BM25Engine("documents.json")


def precision_at_5(results, expected):
    relevant = sum(
        doc.get("category") == expected
        for doc in results[:5]
    )
    return relevant / 5


tfidf_scores = []
bm25_scores = []

print("\nSEARCHIQ RANKING COMPARISON\n")

for query, category in tests:
    tfidf_results = tfidf.search(query)
    bm25_results = bm25.search(query)

    tfidf_p = precision_at_5(tfidf_results, category)
    bm25_p = precision_at_5(bm25_results, category)

    tfidf_scores.append(tfidf_p)
    bm25_scores.append(bm25_p)

    print(f"Query: {query}")
    print(f"TF-IDF: {tfidf_p:.2f}")
    print(f"BM25:   {bm25_p:.2f}")
    print("-" * 40)

tfidf_avg = sum(tfidf_scores) / len(tfidf_scores)
bm25_avg = sum(bm25_scores) / len(bm25_scores)

print("\nFINAL COMPARISON")
print(f"TF-IDF Precision@5: {tfidf_avg:.3f}")
print(f"BM25 Precision@5:   {bm25_avg:.3f}")

if tfidf_avg > 0:
    improvement = (bm25_avg - tfidf_avg) / tfidf_avg * 100
    print(f"BM25 vs TF-IDF: {improvement:+.2f}%")
