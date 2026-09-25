# Movie Recommendation System (MovieLens + ALS)

**Recommends similar movies from 32 million MovieLens ratings using collaborative filtering (implicit ALS).**

![Status](https://img.shields.io/badge/status-prototype-blue) ![Visibility](https://img.shields.io/badge/repo-public-lightgrey) ![Python](https://img.shields.io/badge/-Python-informational) ![pandas](https://img.shields.io/badge/-pandas-informational) ![SciPy](https://img.shields.io/badge/-SciPy-informational) ![implicit (ALS)](https://img.shields.io/badge/-implicit%20(ALS)-informational) ![MovieLens 32M](https://img.shields.io/badge/-MovieLens%2032M-informational)

**movie-recommendation-system** builds an item-to-item movie recommender from the **MovieLens ML-32M** dataset
(≈32 million ratings of ≈87,000 movies by GroupLens). `app/recommender.py` loads `movies.csv` and `ratings.csv`, encodes
user and movie IDs, builds a sparse movie × user matrix, and trains an **Alternating Least Squares (ALS)** matrix-
factorisation model (50 latent factors, 20 iterations) with the `implicit` library. `recommend_movie("Inception")`
finds the first title match and returns the *n* most similar movies with similarity scores.

The README describes a Flask web app with user/item-based filtering and rating UI — **that part is not built**:
`app.py`, `app/routes.py` and `requirements.txt` are empty, and the data path is hard-coded to the author's Mac. The
full 800 MB ratings file is excluded from Git; only `movies.csv` (87,585 movies) and a 10-row ratings sample are included.

## Table of contents

1. [At a glance](#at-a-glance)
2. [Key features](#key-features)
3. [Tech stack](#tech-stack)
4. [Architecture in one picture](#architecture-in-one-picture)
5. [Repository structure](#repository-structure)
6. [Getting started](#getting-started)
7. [Configuration](#configuration)
8. [Available scripts](#available-scripts)
9. [Testing](#testing)
10. [Deployment](#deployment)
11. [Documentation](#documentation)
12. [Project status](#project-status)
13. [Contributing](#contributing)
14. [Security](#security)
15. [Licence](#licence)
16. [Contacts](#contacts)

## At a glance

|  |  |
|---|---|
| What it is | A learning project that, given a movie title, returns the most similar movies based on how millions of users rated them. |
| Who it is for | Data-science learners, recruiters reviewing ML projects. |
| Status | Prototype — recommendation engine works from the command line; web app not built |
| Primary language | Python |
| Hosting | Not deployed — runs locally |
| Repository | Public — `HiravK/movie-recommendation-system` |
| Default branch | `main` |
| Commits / first / latest | 4 commits · 2025-09-07 → 2025-09-12 |
| Contributors | hiravk (3), Hirav Kadikar (1) |

## Key features

- **ALS collaborative filtering** — Sparse movie × user rating matrix → implicit AlternatingLeastSquares (factors 50, regularisation 0.1, 20 iterations, CPU)
- **Similar-movie lookup** — `recommend_movie(title, n=5)` - case-insensitive title search, top-n similar movies with scores, input movie excluded
- **Data loader with fallback** — `data/load_data.py` - loads movies + full ratings, falls back to the 10-row sample if ratings.csv is missing
- **Dataset check script** — `test_load.py` prints whether the CSVs exist and previews them
- **Flask web UI** — Described in README | Not built

## Tech stack

| Layer | Technology | Why it is used |
|---|---|---|
| Language | Python 3 | — |
| Data | pandas, NumPy | Loading and encoding |
| Sparse math | SciPy (coo_matrix) | Memory-efficient rating matrix |
| Model | implicit (ALS) | Collaborative filtering |
| Planned web | Flask | UI (not built) |

## Architecture in one picture

```mermaid
flowchart TB
  CSV[movies.csv + ratings.csv] --> P[pandas: encode IDs]
  P --> M[SciPy sparse matrix movies × users]
  M --> ALS[implicit ALS<br/>50 factors, 20 iters]
  ALS --> SIM[model.similar_items]
  T[title search] --> SIM --> OUT[titles + scores]
```

Full detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Repository structure

```text
movie-recommendation-system/
├── app/
│   ├── recommender.py   # ALS model + recommend_movie()
│   └── routes.py        # empty (planned Flask routes)
├── app.py               # empty (planned Flask entry)
├── data/
│   ├── load_data.py     # loader with sample fallback
│   ├── movies.csv       # 87,585 movies
│   └── ratings_sample.csv
├── test_load.py
└── requirements.txt     # empty
```

## Getting started

### Prerequisites

- Python 3.10+
- ~4 GB free RAM for the full dataset
- MovieLens ML-32M from https://grouplens.org/datasets/movielens/32m/

### Install and run locally

```bash
git clone https://github.com/HiravK/movie-recommendation-system.git
cd movie-recommendation-system
python -m venv .venv && source .venv/bin/activate
pip install pandas numpy scipy implicit
# download ml-32m.zip, unzip ratings.csv into data/
# edit data_path at the top of app/recommender.py to point at ./data
python app/recommender.py
```

## Configuration

No environment variables or secrets are required.

## Available scripts

| Command | What it does |
|---|---|
| `python app/recommender.py` | Train and print recommendations for "Inception" |
| `python data/load_data.py` | Preview data (sample by default) |
| `python test_load.py` | Check the CSVs load (uses the absolute path) |

## Testing

No automated tests; `test_load.py` is a manual data check. See [docs/PROJECT.md](docs/PROJECT.md#quality-and-testing).

## Deployment

Not deployed. Step-by-step: [docs/RUNBOOK.md](docs/RUNBOOK.md).

## Documentation

Every document below is part of the project's controlled documentation set.

| Document | Audience | What it answers |
|---|---|---|
| [README](README.md) | Everyone | What is it, how do I run it, where is everything? |
| [Project Overview (in depth)](docs/PROJECT.md) | Everyone | Why it exists, every feature explained, timeline, quality, security, risks, glossary |
| [Product Requirements (PRD)](docs/PRD.md) | Product, business, engineering | What problem, for whom, what must it do, how is success measured? |
| [Architecture](docs/ARCHITECTURE.md) | Engineers, architects | How is it built, how does data flow, where does it run, why? |
| [Runbook](docs/RUNBOOK.md) | Engineers, operators | How do I set it up, configure, deploy, roll back and troubleshoot it? |
| [Session Handover](docs/SESSION_HANDOVER.md) | Next owner / next session | Where exactly did work stop and what is next? |

## Project status

The ALS recommender works from the terminal with the full MovieLens dataset. The Flask app, requirements file and
portable paths were never completed, and the README contains a pasted AI-assistant reply at the end. No work in progress.

Latest hand-off notes: [docs/SESSION_HANDOVER.md](docs/SESSION_HANDOVER.md).

## Contributing

Branch from the default branch (`feat/…`, `fix/…`), use Conventional Commit messages, open a pull request, and update the docs in the same PR.

## Security

Please do not open public issues for vulnerabilities; contact the maintainer privately. Security design is covered in [docs/PROJECT.md](docs/PROJECT.md#security-and-privacy).

## Licence

No licence file is present, so all rights are reserved by the owner by default. Add a `LICENSE` file before accepting outside contributions or reuse.

## Contacts

| Role | Name | Contact |
|---|---|---|
| Owner / maintainer | Hirav Kadikar | [@HiravK](https://github.com/HiravK) |
