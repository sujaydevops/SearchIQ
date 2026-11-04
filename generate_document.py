
import json
import random

topics = {
    "Python Programming": [
        "Python functions classes objects and programming",
        "Python loops variables and data structures",
        "Python decorators generators and modules"
    ],
    "Machine Learning": [
        "Machine learning algorithms and model training",
        "Supervised learning classification and regression",
        "Neural networks and deep learning with Python"
    ],
    "Web Development": [
        "HTML CSS JavaScript and responsive web design",
        "Flask backend development and REST APIs",
        "Frontend development and web applications"
    ],
    "Data Structures": [
        "Arrays linked lists stacks and queues",
        "Binary trees graphs and searching algorithms",
        "Sorting algorithms and computational complexity"
    ],
    "Database Systems": [
        "SQL queries joins and relational databases",
        "Database indexing optimization and transactions",
        "MySQL PostgreSQL and database management"
    ]
}

random.seed(42)

documents = []

for i in range(10000):
    topic = random.choice(list(topics.keys()))
    content = random.choice(topics[topic])

    documents.append({
        "id": i + 1,
        "title": f"{topic} - Document {i + 1}",
        "content": content
    })

with open("documents.json", "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=2)

print(f"Successfully generated {len(documents)} documents!")
