
import json
import time
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


class SearchEngine:
    def __init__(self, filename):
        print("Loading TF-IDF documents...")

        with open(filename, "r", encoding="utf-8") as file:
            self.documents = json.load(file)

        texts = [
            doc.get("title", "") + " " + doc.get("content", "")
            for doc in self.documents
        ]

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=50000,
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.95,
            sublinear_tf=True,
            dtype=np.float32
        )

        self.matrix = self.vectorizer.fit_transform(texts)
        print(f"TF-IDF ready: {len(self.documents)} documents")

    def search(self, query, top_k=50):
        start = time.perf_counter()

        if not query.strip() or top_k <= 0:
            return []

        query_vector = self.vectorizer.transform([query])
        scores = (self.matrix @ query_vector.T).toarray().ravel()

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

        print(f"TF-IDF search: {(time.perf_counter()-start)*1000:.2f} ms")
        return results
