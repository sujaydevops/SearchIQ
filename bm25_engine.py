
import json
import re
import time
import numpy as np
from rank_bm25 import BM25Okapi


class BM25Engine:
    def __init__(self, filename):
        print("Loading BM25 documents...")

        with open(filename, "r", encoding="utf-8") as file:
            self.documents = json.load(file)

        tokenized = [
            self.tokenize(
                doc.get("title", "") + " " + doc.get("content", "")
            )
            for doc in self.documents
        ]

        self.model = BM25Okapi(tokenized)
        print(f"BM25 ready: {len(self.documents)} documents")

    @staticmethod
    def tokenize(text):
        return re.findall(r"\b\w+\b", text.lower())

    def search(self, query, top_k=50):
        start = time.perf_counter()

        tokens = self.tokenize(query)
        if not tokens or top_k <= 0:
            return []

        scores = self.model.get_scores(tokens)
        count = min(top_k, len(scores))
        ranked = np.argsort(scores)[::-1][:count]

        results = []

        for index in ranked:
            if scores[index] <= 0:
                continue

            results.append({
                **self.documents[index],
                "score": round(float(scores[index]), 6)
            })

        print(f"BM25 search: {(time.perf_counter()-start)*1000:.2f} ms")
        return results
