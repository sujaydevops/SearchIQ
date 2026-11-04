
import json
import re
import statistics
from search_engine import SearchEngine

engine = SearchEngine("documents.json")

# Query and expected topic/category pairs.
# These are proxy relevance labels, not human judgments.
test_cases = [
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

def keyword_search(query, top_k=5):
    terms = set(re.findall(r"\b\w+\b", query.lower()))
    scored = []

    for doc in engine.documents:
        text = (doc["title"] + " " + doc["content"]).lower()
        words = set(re.findall(r"\b\w+\b", text))
        score = len(terms & words)

        if score > 0:
            scored.append((score, doc))

    scored.sort(key=lambda item: item[0], reverse=True)

    return [doc for _, doc in scored[:top_k]]


def precision_at_k(results, category, k=5):
    relevant = sum(
        doc.get("category") == category
        for doc in results[:k]
    )
    return relevant / k


baseline_scores = []
tfidf_scores = []

print("\nSEARCHIQ RELEVANCE EVALUATION")
print("-" * 75)

for query, category in test_cases:
    baseline_results = keyword_search(query)
    tfidf_results = engine.search(query, top_k=5)

    baseline = precision_at_k(baseline_results, category)
    tfidf = precision_at_k(tfidf_results, category)

    baseline_scores.append(baseline)
    tfidf_scores.append(tfidf)

    print(f"\nQuery: {query}")
    print(f"Expected category: {category}")
    print(f"Keyword Precision@5: {baseline:.2f}")
    print(f"TF-IDF Precision@5:  {tfidf:.2f}")


baseline_avg = statistics.mean(baseline_scores)
tfidf_avg = statistics.mean(tfidf_scores)

print("\n" + "=" * 75)
print("FINAL RESULTS")
print("=" * 75)
print(f"Keyword baseline Precision@5: {baseline_avg:.3f}")
print(f"TF-IDF Precision@5:          {tfidf_avg:.3f}")

if baseline_avg > 0:
    improvement = (
        (tfidf_avg - baseline_avg) / baseline_avg
    ) * 100

    print(f"Relative improvement: {improvement:.2f}%")
else:
    print("Relative improvement: undefined (zero baseline)")

report = {
    "dataset_size": len(engine.documents),
    "queries_evaluated": len(test_cases),
    "baseline_precision_at_5": baseline_avg,
    "tfidf_precision_at_5": tfidf_avg
}

with open("evaluation_results.json", "w") as file:
    json.dump(report, file, indent=2)

print("\nResults saved to evaluation_results.json")
