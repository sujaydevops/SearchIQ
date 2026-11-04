# SearchIQ — Intelligent Document Search Engine

SearchIQ is a Flask-based document search engine built using Python, information retrieval algorithms, and a responsive web interface.

## Features

- Search across 10,000 real discussion documents from the 20 Newsgroups dataset
- BM25 relevance ranking
- TF-IDF vector-space search
- Hybrid search using Reciprocal Rank Fusion (RRF)
- Search autocomplete
- Keyword highlighting
- Search result pagination
- Full-document viewer
- Search response time measurement

## Tech Stack

Python, Flask, NumPy, Scikit-learn, Rank-BM25, HTML, CSS, and JavaScript.

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/YOUR_USERNAME/SearchIQ.git
cd SearchIQ
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Generate the document dataset:

```bash
python load_documents.py
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:5000.

## Search Algorithms

**BM25:** Probabilistic term-based document ranking.

**TF-IDF:** Vector-space ranking using term frequency and inverse document frequency.

**Hybrid:** Combines BM25 and TF-IDF rankings through Reciprocal Rank Fusion.

## Evaluation

Earlier experiments on a 10-query category-based relevance test produced:

| Algorithm | Precision@5 |
|---|---:|
| Keyword baseline | 0.820 |
| BM25 | 0.800 |
| TF-IDF | 0.700 |
| Hybrid | Pending evaluation |

These are preliminary measurements using document categories as relevance proxies, not a comprehensive search-quality benchmark.

## Future Improvements

- Hybrid search evaluation
- Search performance dashboard
- Improved relevance judgments
- Automated tests
- Public deployment

## Dataset

20 Newsgroups, accessed through scikit-learn. The dataset is downloaded locally and is not included in this repository.