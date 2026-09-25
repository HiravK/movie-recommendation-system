# Architecture Document — Movie Recommendation System (MovieLens + ALS)

| Field | Value |
|---|---|
| Document ID | MOVREC-ARCH |
| Project | Movie Recommendation System (MovieLens + ALS) |
| Repository | [`HiravK/movie-recommendation-system`](https://github.com/HiravK/movie-recommendation-system) |
| Version | 1.0 |
| Status | Approved — living document |
| Owner | Hirav Kadikar |
| Classification | Public |
| Last updated | 2026-09-25 |

> **Purpose:** Explains how the system is built: its parts, how data moves, where it runs, and why it was built this way. Structured on the C4 model and arc42.


## 1. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | 2026-09-25 | Hirav Kadikar | Full documentation suite generated from a complete review of the repository. |


## 2. Introduction and goals

Offline, single-process Python. On import, `app/recommender.py` reads both CSVs with pandas, converts user and movie
IDs to categorical codes, builds a SciPy `coo_matrix` of ratings (rows = movies, columns = users), trains
`implicit.als.AlternatingLeastSquares`, and exposes `recommend_movie`. Similarity comes from `model.similar_items` on
the learned item factors. There is no server or database; `data/load_data.py` is a separate helper that is not yet used
by the recommender.


### Quality goals (in priority order)

| Priority | Quality attribute | What it means here |
|---|---|---|
| 1 | Scalability | Handles 32M ratings with sparse matrices |
| 2 | Simplicity | One script to run |
| 3 | Explainability | Item-to-item similarity is easy to describe |


## 3. Constraints

- MovieLens licence - research/non-commercial use; the dataset must not be redistributed (hence excluded from Git).


## 4. System context (C4 level 1)

Who and what the system talks to.

```mermaid
flowchart LR
  G[GroupLens MovieLens ML-32M] -->|download| D[data/ movies.csv, ratings.csv]
  D --> R[app/recommender.py]
  U[User at terminal] -->|title| R
  R -->|top-5 similar movies| U
```

| External actor / system | Interaction |
|---|---|
| MovieLens ML-32M (GroupLens) | Ratings and movie metadata |
| implicit | ALS model |
| pandas, NumPy, SciPy | Data handling, sparse matrices |


## 5. Containers (C4 level 2)

```mermaid
flowchart TB
  CSV[movies.csv + ratings.csv] --> P[pandas: encode IDs]
  P --> M[SciPy sparse matrix movies × users]
  M --> ALS[implicit ALS<br/>50 factors, 20 iters]
  ALS --> SIM[model.similar_items]
  T[title search] --> SIM --> OUT[titles + scores]
```


## 6. Components (C4 level 3)

| Component | Location | Responsibility |
|---|---|---|
| Recommender | `app/recommender.py` | Load data, train ALS, recommend_movie() |
| Data loader | `data/load_data.py` | Load movies + ratings with sample fallback |
| Data | `data/movies.csv, data/ratings_sample.csv` | Movie metadata (87,585 rows) and a 10-row ratings sample |
| Check script | `test_load.py` | Verify CSVs load |
| Empty placeholders | `app.py, app/routes.py, requirements.txt` | Planned Flask app and dependencies |


## 7. Runtime view — key flows


### Recommend similar movies

```mermaid
sequenceDiagram
  actor U as User
  participant R as recommender.py
  participant M as ALS model
  U->>R: recommend_movie("Inception", 5)
  R->>R: find first title containing "Inception"
  R->>R: map movieId → internal index
  R->>M: similar_items(index, 15)
  M-->>R: indices + scores
  R->>R: skip input movie, map to titles
  R-->>U: 5 (title, score) pairs
```


## 8. Data architecture

Two CSV files from MovieLens. `movies.csv` (movieId, title, genres) is committed. `ratings.csv` (userId, movieId,
rating, timestamp; ≈32M rows, ~800 MB) must be downloaded separately and is git-ignored; `ratings_sample.csv` has 10 rows
for smoke tests. Nothing is persisted after a run — the model is retrained each time.


### Entity: movies.csv

| Field | Type | Description |
|---|---|---|
| `movieId` | int | MovieLens id |
| `title` | string | "Title (Year)" |
| `genres` | string | Pipe-separated genres |


### Entity: ratings.csv

| Field | Type | Description |
|---|---|---|
| `userId` | int | Anonymous user id |
| `movieId` | int | → movies.movieId |
| `rating` | float 0.5–5 | Star rating |
| `timestamp` | int | Unix time |


## 9. Deployment view

Not deployed.

| Environment | Where | Notes |
|---|---|---|
| Local | Terminal | Python 3.10+ with implicit installed |


## 10. Technology stack

| Layer | Technology | Why |
|---|---|---|
| Language | Python 3 | — |
| Data | pandas, NumPy | Loading and encoding |
| Sparse math | SciPy (coo_matrix) | Memory-efficient rating matrix |
| Model | implicit (ALS) | Collaborative filtering |
| Planned web | Flask | UI (not built) |


## 11. Cross-cutting concepts


### Data licensing

MovieLens data is for research/education; it is excluded from the repo and must be downloaded from GroupLens.


### Explicit vs implicit feedback

ALS from `implicit` is designed for implicit signals; star ratings are used directly as confidence weights, which works for similarity but is not a rating predictor.


## 12. Architecture decisions (ADR log)


### ADR-01: Use implicit ALS instead of pairwise cosine similarity

|  |  |
|---|---|
| Status | Accepted |
| Date | 2025-09-07 |
| Context | Pairwise similarity over 87k × 200k users is too large for a laptop. |
| Decision | Factorise the sparse matrix with ALS (50 factors) and use item-factor similarity. |
| Consequences | Trains in minutes; Results depend on hyperparameters; no rating prediction |
| Alternatives considered | — |


### ADR-02: Keep the full dataset out of Git

|  |  |
|---|---|
| Status | Accepted |
| Date | 2025-09-07 |
| Context | ratings.csv is ~800 MB and licensed. |
| Decision | Ignore it; ship movies.csv and a tiny sample. |
| Consequences | Repo stays small; Users must download ML-32M |
| Alternatives considered | — |


## 13. Quality scenarios

| Scenario | Expected response |
|---|---|
| Title not found | Prints "No movie found" and returns an empty list |
| Title matches many films | Uses the first match (may not be the intended one) |


## 14. Risks and technical debt

Full register in [PROJECT.md](PROJECT.md#risks-and-technical-debt). Top items:

- **Others cannot run the project** — Fix paths and requirements
- **README promises features not built** — Update README (done in this documentation)


## 15. Glossary

See [PROJECT.md](PROJECT.md#glossary).
