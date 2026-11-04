
import json
from sklearn.datasets import fetch_20newsgroups

print("Downloading real documents...")

dataset = fetch_20newsgroups(
    subset="all",
    remove=("headers", "footers", "quotes"),
    download_if_missing=True
)

documents = []

for index, content in enumerate(dataset.data):
    content = content.strip()

    if len(content) < 100:
        continue

    category = dataset.target_names[dataset.target[index]]

    documents.append({
        "id": len(documents) + 1,
        "title": f"Document {index + 1}",
        "content": content[:5000],
        "category": category
    })

    if len(documents) >= 10000:
        break

with open("documents.json", "w", encoding="utf-8") as file:
    json.dump(documents, file, ensure_ascii=False, indent=2)

print(f"Successfully saved {len(documents)} real documents!")
print(f"Categories: {len(set(d['category'] for d in documents))}")
