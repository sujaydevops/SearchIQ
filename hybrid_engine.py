
import time


class HybridSearchEngine:
    def __init__(self, bm25_engine, tfidf_engine, rrf_k=60):
        self.bm25 = bm25_engine
        self.tfidf = tfidf_engine
        self.rrf_k = rrf_k
        self.documents = bm25_engine.documents

    def search(self, query, top_k=50):
        start = time.perf_counter()

        if not query.strip() or top_k <= 0:
            return []

        candidate_count = min(
            len(self.documents),
            max(100, top_k * 4)
        )

        bm25_results = self.bm25.search(
            query, top_k=candidate_count
        )
        tfidf_results = self.tfidf.search(
            query, top_k=candidate_count
        )

        fused_scores = {}
        document_map = {}

        for ranking in (bm25_results, tfidf_results):
            for rank, doc in enumerate(ranking, start=1):
                doc_id = doc["id"]

                fused_scores[doc_id] = (
                    fused_scores.get(doc_id, 0.0)
                    + 1.0 / (self.rrf_k + rank)
                )

                document_map[doc_id] = doc

        ranked_ids = sorted(
            fused_scores,
            key=lambda doc_id: (
                -fused_scores[doc_id],
                doc_id
            )
        )

        results = [
            {
                **document_map[doc_id],
                "score": round(fused_scores[doc_id], 6)
            }
            for doc_id in ranked_ids[:top_k]
        ]

        print(
            f"Hybrid search: "
            f"{(time.perf_counter()-start)*1000:.2f} ms"
        )

        return results
