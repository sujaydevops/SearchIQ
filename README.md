
# SearchIQ — Intelligent Information Retrieval Engine

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Documents](https://img.shields.io/badge/Dataset-10K_Documents-blue)
![Status](https://img.shields.io/badge/Status-Active_Development-green)

## Overview

SearchIQ is an information retrieval platform designed to explore document indexing, relevance ranking, search optimization, and backend system architecture.

The application indexes 10,000 real-world discussion documents and implements three retrieval strategies: TF-IDF, BM25, and Hybrid Reciprocal Rank Fusion (RRF).

The project focuses on measurable retrieval quality, modular architecture, and extensibility toward semantic search and retrieval-augmented generation (RAG).

## Core Features

- TF-IDF vector-space retrieval
- BM25 probabilistic relevance ranking
- Hybrid ranking using Reciprocal Rank Fusion
- Document indexing and preprocessing
- Real-time autocomplete suggestions
- Keyword highlighting
- Paginated search results
- Full-document viewer
- REST-style API endpoints
- Search latency measurement
- Retrieval accuracy evaluation
- Responsive web interface

## System Architecture

```mermaid
flowchart TD
    A[Web Client] --> B[Flask API]
    B --> C[BM25 Engine]
    B --> D[TF-IDF Engine]
    B --> E[Hybrid RRF Engine]
    E --> C
    E --> D
    F[(Document Dataset)] --> C
    F --> D
    C --> G[Ranked Results]
    D --> G
    E --> G
    G --> H[Pagination and Snippets]
    H --> A
```

## Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Numerical Computing | NumPy |
| Information Retrieval | Scikit-learn, Rank-BM25 |
| Frontend | HTML, CSS, JavaScript |
| Data Storage | JSON |
| Version Control | Git and GitHub |
| Evaluation | Precision@K and latency |

## Retrieval Algorithms

### TF-IDF

Term Frequency-Inverse Document Frequency represents documents as sparse numerical vectors based on term importance.

SearchIQ ranks documents by comparing query vectors against indexed document vectors.

### BM25

Best Matching 25 is a probabilistic ranking function that considers:

- Term frequency
- Inverse document frequency
- Document length normalization
- Term frequency saturation

BM25 provides a strong baseline for lexical information retrieval.

### Hybrid Reciprocal Rank Fusion

SearchIQ combines BM25 and TF-IDF rankings using Reciprocal Rank Fusion.

The fusion score is calculated as:

$$
RRF(d) = \sum_{i=1}^{n}\frac{1}{k+r_i(d)}
$$

Where:

- d represents a document.
- k is the rank smoothing constant.
- r represents the document's position in a ranking.
- n represents the number of retrieval systems.

The current implementation uses a smoothing constant of 60.

Rank fusion combines retrieval results without requiring directly comparable raw scoring scales.

## Performance Evaluation

Preliminary experiments used 10 search queries and document categories as relevance proxies.

| Algorithm | Precision@5 |
|---|---:|
| Keyword Baseline | 0.820 |
| TF-IDF | 0.700 |
| BM25 | 0.800 |
| Hybrid RRF | Pending evaluation |

BM25 achieved a 14.29% relative improvement over TF-IDF in the earlier experiment.

The keyword baseline achieved the highest Precision@5 in this preliminary evaluation.

These results are not comprehensive relevance judgments and should not be interpreted as production search accuracy.

Future evaluations will include:

- Precision@10
- Recall@10
- Mean Reciprocal Rank
- NDCG@10
- P50 and P95 search latency
- Memory consumption
- Index construction time

## Project Structure

```text
SearchIQ/
├── app.py
├── search_engine.py
├── bm25_engine.py
├── hybrid_engine.py
├── load_documents.py
├── generate_document.py
├── benchmark.py
├── compare_engines.py
├── evaluate.py
├── evaluation_results.json
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sujaydevops/SearchIQ.git
cd SearchIQ
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the dataset

```bash
python load_documents.py
```

This downloads and preprocesses the 20 Newsgroups dataset and generates documents.json locally.

### 5. Start the application

```bash
python app.py
```

Open the application at:

http://127.0.0.1:5000

The current Flask development server is intended for local development, not production deployment.

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Search interface |
| GET | /api/search | Retrieve ranked documents |
| GET | /api/document/{id} | Retrieve full document |
| GET | /api/suggestions | Retrieve autocomplete suggestions |
| GET | /api/stats | Retrieve dataset statistics |

### Search Request

```http
GET /api/search?q=computer+graphics&algorithm=hybrid&page=1
```

### Query Parameters

| Parameter | Description | Default |
|---|---|---|
| q | Search query | Empty |
| algorithm | bm25, tfidf, or hybrid | hybrid |
| page | Search result page | 1 |

The API retrieves up to 50 ranked documents per query and displays 10 results per page.

### Search Response Fields

- query
- algorithm
- results
- total
- page
- pages
- time_ms

Each search result contains a document ID, title, category, snippet, and relevance score.

### Dataset Statistics

```http
GET /api/stats
```

### Autocomplete

```http
GET /api/suggestions?q=comp
```

## Running Evaluations

```bash
python evaluate.py
python compare_engines.py
python benchmark.py
```

The existing scripts provide preliminary retrieval evaluation and benchmarking. Unified evaluation across all retrieval engines remains planned.

## Engineering Decisions

### Modular Retrieval Architecture

Each ranking algorithm is implemented in a separate module to improve maintainability and support independent experimentation.

### Rank-Based Fusion

Reciprocal Rank Fusion is used to combine retrieval systems without requiring raw score normalization.

### Local Dataset Generation

The document dataset is generated locally rather than committed to GitHub to reduce repository size and avoid unnecessary redistribution of historical discussion content.

### Performance Measurement

Search execution time is measured using Python's high-resolution performance counter.

## Current Limitations

- Search indexes are constructed at application startup.
- Retrieval is currently based on lexical matching.
- Hybrid retrieval quality requires further evaluation.
- Search results are limited to the top 50 documents.
- The dataset contains historical discussion content.
- Production deployment and automated testing remain planned.

## Development Roadmap

- [x] TF-IDF retrieval
- [x] BM25 retrieval
- [x] Hybrid rank fusion
- [x] Search API
- [x] Autocomplete
- [x] Pagination
- [x] Document viewer
- [x] Preliminary benchmarking
- [ ] Unified evaluation framework
- [ ] Automated unit and integration tests
- [ ] GitHub Actions CI
- [ ] Semantic vector search
- [ ] Persistent search indexes
- [ ] Cross-encoder reranking
- [ ] Retrieval-augmented generation
- [ ] Docker containerization
- [ ] Production deployment
- [ ] Large-scale performance testing

## Dataset

SearchIQ uses the 20 Newsgroups dataset available through scikit-learn.

The dataset loader removes headers, footers, and quoted text, filters short documents, and limits document content to 5,000 characters.

Dataset documentation:

https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset

## Development Workflow

The project follows an incremental development approach:

1. Implement focused engineering improvements.
2. Validate application behavior.
3. Measure performance where applicable.
4. Create descriptive Git commits.
5. Review and merge stable changes.

## Project Objectives

SearchIQ is an ongoing software engineering project exploring:

- Information retrieval
- Search relevance optimization
- Natural language processing
- Backend engineering
- API development
- Performance benchmarking
- Scalable system design
- AI-powered knowledge retrieval

## Repository

https://github.com/sujaydevops/SearchIQ
