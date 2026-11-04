
import time
import statistics
from search_engine import SearchEngine

engine = SearchEngine("documents.json")

queries = [
    "computer graphics",
    "space exploration",
    "medical research",
    "computer hardware",
    "science and technology",
    "software programming",
    "computer operating systems",
    "electronics engineering",
    "sports equipment",
    "political discussion"
]

# Warm up the engine
for query in queries:
    engine.search(query)

times = []

for query in queries:
    start = time.perf_counter()

    results = engine.search(query)

    elapsed = (time.perf_counter() - start) * 1000
    times.append(elapsed)

    print(f"{query}: {elapsed:.2f} ms, {len(results)} results")

print("\n--- SEARCHIQ BENCHMARK ---")
print(f"Total documents: {len(engine.documents)}")
print(f"Average latency: {statistics.mean(times):.2f} ms")
print(f"Median latency: {statistics.median(times):.2f} ms")
print(f"Fastest query: {min(times):.2f} ms")
print(f"Slowest query: {max(times):.2f} ms")
