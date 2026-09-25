# Project Overview (In Depth) — Movie Recommendation System (MovieLens + ALS)

| Field | Value |
|---|---|
| Document ID | MOVREC-PROJECT |
| Project | Movie Recommendation System (MovieLens + ALS) |
| Repository | [`HiravK/movie-recommendation-system`](https://github.com/HiravK/movie-recommendation-system) |
| Version | 1.0 |
| Status | Approved — living document |
| Owner | Hirav Kadikar |
| Classification | Public |
| Last updated | 2026-09-25 |

> **Purpose:** The complete, plain-English explanation of this project: why it exists, what it does, how every part works, how it evolved, its quality, security, risks and vocabulary.


## 1. The project in one paragraph

**movie-recommendation-system** builds an item-to-item movie recommender from the **MovieLens ML-32M** dataset
(≈32 million ratings of ≈87,000 movies by GroupLens). `app/recommender.py` loads `movies.csv` and `ratings.csv`, encodes
user and movie IDs, builds a sparse movie × user matrix, and trains an **Alternating Least Squares (ALS)** matrix-
factorisation model (50 latent factors, 20 iterations) with the `implicit` library. `recommend_movie("Inception")`
finds the first title match and returns the *n* most similar movies with similarity scores.

The README describes a Flask web app with user/item-based filtering and rating UI — **that part is not built**:
`app.py`, `app/routes.py` and `requirements.txt` are empty, and the data path is hard-coded to the author's Mac. The
full 800 MB ratings file is excluded from Git; only `movies.csv` (87,585 movies) and a 10-row ratings sample are included.


## 2. Background and why it exists

With tens of thousands of films, people struggle to find what to watch next. Collaborative filtering uses the ratings
of many users to find movies that are liked by the same people, without needing genre rules.


## 3. Fact sheet

|  |  |
|---|---|
| Repository | Public — `HiravK/movie-recommendation-system` |
| Status | Prototype — recommendation engine works from the command line; web app not built |
| Live URL | — |
| Hosting | Not deployed — runs locally |
| Primary language | Python |
| Default branch | `main` |
| History | 4 commits from 2025-09-07 to 2025-09-12 |
| Contributors | hiravk (3 commits), Hirav Kadikar (1 commits) |


## 4. Features explained


### ALS collaborative filtering

Sparse movie × user rating matrix → implicit AlternatingLeastSquares (factors 50, regularisation 0.1, 20 iterations, CPU)


### Similar-movie lookup

`recommend_movie(title, n=5)` - case-insensitive title search, top-n similar movies with scores, input movie excluded


### Data loader with fallback

`data/load_data.py` - loads movies + full ratings, falls back to the 10-row sample if ratings.csv is missing


### Dataset check script

`test_load.py` prints whether the CSVs exist and previews them


### Flask web UI

Described in README | Not built


## 5. How it works end to end

Offline, single-process Python. On import, `app/recommender.py` reads both CSVs with pandas, converts user and movie
IDs to categorical codes, builds a SciPy `coo_matrix` of ratings (rows = movies, columns = users), trains
`implicit.als.AlternatingLeastSquares`, and exposes `recommend_movie`. Similarity comes from `model.similar_items` on
the learned item factors. There is no server or database; `data/load_data.py` is a separate helper that is not yet used
by the recommender.


### Get recommendations (today)

1. Download ml-32m.zip from GroupLens and put ratings.csv and movies.csv in data/
1. Edit data_path in app/recommender.py to your folder
1. Run `python app/recommender.py`
1. The model trains and prints the top 5 movies similar to "Inception"

Diagrams and component detail: [ARCHITECTURE.md](ARCHITECTURE.md).


## 6. Technology choices

| Layer | Technology | Why it is used |
|---|---|---|
| Language | Python 3 | — |
| Data | pandas, NumPy | Loading and encoding |
| Sparse math | SciPy (coo_matrix) | Memory-efficient rating matrix |
| Model | implicit (ALS) | Collaborative filtering |
| Planned web | Flask | UI (not built) |


## 7. Codebase tour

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

| Component | Location | What it does |
|---|---|---|
| Recommender | `app/recommender.py` | Load data, train ALS, recommend_movie() |
| Data loader | `data/load_data.py` | Load movies + ratings with sample fallback |
| Data | `data/movies.csv, data/ratings_sample.csv` | Movie metadata (87,585 rows) and a 10-row ratings sample |
| Check script | `test_load.py` | Verify CSVs load |
| Empty placeholders | `app.py, app/routes.py, requirements.txt` | Planned Flask app and dependencies |


## 8. Project timeline

| Phase | Scope | Status |
|---|---|---|
| v0.1 (2025-09-07) | ALS recommender, data loader, sample data | Done |
| v0.2 | requirements.txt, relative paths, CLI argument for the title | Planned |
| v1 | Flask UI (search + results), cached trained model | Proposed |

Recent commits:

```text
2025-09-12  Update
2025-09-08  Update README.md
2025-09-07  Fix large file issue: Remove large ratings.csv, add sample data and README
2025-09-07  Initial commit: Movie recommendation system with Flask app and collaborative filtering
```


## 9. Team and ownership

| Person / group | Role | Interest |
|---|---|---|
| Hirav Kadikar | Owner and developer | Learning recommender systems, portfolio |


## Quality and testing

No automated tests; `test_load.py` is a manual data check.

Acceptance checks to run before every release:

| # | Area | Check | Expected result |
|---|---|---|---|
| 1 | Data | python data/load_data.py | Prints first rows of movies and sample ratings |
| 2 | Model | Run recommender with full data | Training completes; 5 recommendations for Inception |
| 3 | Edge | recommend_movie("zzzz") | Empty list, message printed |

Recommended improvements:

- Add pytest tests on the sample data (encode IDs, train a tiny model, check recommend_movie shape).


## Security and privacy

| Area | Current state |
|---|---|
| Authentication | None — no user accounts. |
| Authorisation | Not applicable. |
| Data handled | Public MovieLens data only (anonymous user IDs). |
| Secrets | No secrets required. |
| Transport | HTTPS via the hosting provider. |

| Threat | Scenario | Mitigation | Status |
|---|---|---|---|
| Licence | Redistributing MovieLens data | Keep data out of Git | Mitigated |

No personal data.


## Risks and technical debt

| ID | Category | Risk | Score (L×I) | Mitigation |
|---|---|---|---|---|
| R-01 | Reproducibility | Others cannot run the project | 10 (Medium) | Fix paths and requirements |
| R-02 | Reputation | README promises features not built | 8 (Medium) | Update README (done in this documentation) |

| Tech debt | Severity | Fix |
|---|---|---|
| Absolute paths | High | Relative paths |
| Empty files | Medium | Implement or delete |
| Loader not used by recommender | Low | Reuse load_data() |


## How to use it


### Get recommendations

1. Follow Setup to install packages and download the data
1. Run `python app/recommender.py`
1. To try another film, change "Inception" at the bottom of the file or call recommend_movie("Your Title") in Python


## Glossary

| Term | Meaning |
|---|---|
| **ALS** | Alternating Least Squares — factorises the rating matrix into user and item vectors |
| **Collaborative filtering** | Recommending items based on the behaviour of many users |
| **Latent factors** | Hidden dimensions learned by the model (50 here) |
| **MovieLens** | Public movie-rating datasets by GroupLens Research |
| **Sparse matrix** | Matrix storing only non-empty cells |
