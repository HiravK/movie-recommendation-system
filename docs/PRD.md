# Product Requirements Document (PRD) — Movie Recommendation System (MovieLens + ALS)

| Field | Value |
|---|---|
| Document ID | MOVREC-PRD |
| Project | Movie Recommendation System (MovieLens + ALS) |
| Repository | [`HiravK/movie-recommendation-system`](https://github.com/HiravK/movie-recommendation-system) |
| Version | 1.0 |
| Status | Approved — living document |
| Owner | Hirav Kadikar |
| Classification | Public |
| Last updated | 2026-09-25 |

> **Purpose:** Defines what the product must do, for whom, and how success is measured. It is the single source of truth for scope.


## 1. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | 2026-09-25 | Hirav Kadikar | Full documentation suite generated from a complete review of the repository. |


## 2. Executive summary

**movie-recommendation-system** builds an item-to-item movie recommender from the **MovieLens ML-32M** dataset
(≈32 million ratings of ≈87,000 movies by GroupLens). `app/recommender.py` loads `movies.csv` and `ratings.csv`, encodes
user and movie IDs, builds a sparse movie × user matrix, and trains an **Alternating Least Squares (ALS)** matrix-
factorisation model (50 latent factors, 20 iterations) with the `implicit` library. `recommend_movie("Inception")`
finds the first title match and returns the *n* most similar movies with similarity scores.

The README describes a Flask web app with user/item-based filtering and rating UI — **that part is not built**:
`app.py`, `app/routes.py` and `requirements.txt` are empty, and the data path is hard-coded to the author's Mac. The
full 800 MB ratings file is excluded from Git; only `movies.csv` (87,585 movies) and a 10-row ratings sample are included.


## 3. Problem statement

With tens of thousands of films, people struggle to find what to watch next. Collaborative filtering uses the ratings
of many users to find movies that are liked by the same people, without needing genre rules.


## 4. Goals and non-goals


### 4.1 Goals

- Train a recommender on the full MovieLens 32M dataset on a laptop.
- Return good "because you liked X" suggestions for any title.
- (Planned) expose it through a simple Flask web page.


### 4.2 Non-goals (explicitly out of scope)

- Per-user personalised home feeds (only item-to-item similarity today).
- Real-time model updates.


## 5. Stakeholders (RACI)

| Stakeholder | Role | R/A/C/I | Interest |
|---|---|---|---|
| Hirav Kadikar | Owner and developer | R/A | Learning recommender systems, portfolio |


_R = Responsible, A = Accountable, C = Consulted, I = Informed._


## 6. Users and personas


### Movie fan

Just watched a film and wants similar ones.
needs[]: Type a title ;; Get 5 good suggestions


### Reviewer / recruiter

Evaluates ML skills.
needs[]: Clear explanation of the model ;; Reproducible run


## 7. User stories

| ID | As a… | I want to… | So that… | Priority |
|---|---|---|---|---|
| US-01 | movie fan | to enter a movie I liked and get similar movies | I find what to watch next | Must |
| US-02 | developer | to run on a small sample without downloading 800 MB | I can test quickly | Should |
| US-03 | movie fan | a web page instead of the terminal | I can use it easily | Could |


## 8. Functional requirements

| ID | Area | Requirement | MoSCoW | Status |
|---|---|---|---|---|
| FR-01 | Model | Train ALS on MovieLens ratings | Must | Done |
| FR-02 | Model | Return top-n similar movies for a title | Must | Done |
| FR-03 | Data | Work with sample data when full data missing | Should | Done in load_data.py (recommender.py does not use it) |
| FR-04 | Web | Flask pages to search and rate | Could | Not built |
| FR-05 | Setup | requirements.txt with dependencies | Must | Not done (file empty) |
| FR-06 | Portability | Relative data paths | Must | Not done (absolute path in recommender.py and test_load.py) |


## 9. Non-functional requirements

| ID | Category | Requirement | Current status |
|---|---|---|---|
| NFR-01 | Performance | Train on 32M ratings in minutes on a laptop CPU | Met (sparse matrix + implicit) |
| NFR-02 | Memory | Fit ratings in RAM | Partly met (~2–3 GB for full dataset) |
| NFR-03 | Reproducibility | Anyone can clone and run | Not met |


## 10. User experience and key flows


### Get recommendations (today)

1. Download ml-32m.zip from GroupLens and put ratings.csv and movies.csv in data/
1. Edit data_path in app/recommender.py to your folder
1. Run `python app/recommender.py`
1. The model trains and prints the top 5 movies similar to "Inception"


## 11. Success metrics (KPIs)

| Metric | Target | How it is measured |
|---|---|---|
| Training time (full data, CPU) | < 10 min | Console timing |
| Recommendation quality | Similar titles are sensible for 10 well-known films | Manual review |


## 12. Assumptions, constraints and dependencies


### Assumptions

- MovieLens explicit ratings (0.5–5) are fed to ALS as implicit confidence values.


### Constraints

- MovieLens licence - research/non-commercial use; the dataset must not be redistributed (hence excluded from Git).


### External dependencies

| Dependency | Used for | Risk if unavailable |
|---|---|---|
| MovieLens ML-32M (GroupLens) | Ratings and movie metadata | Licence terms; large download |
| implicit | ALS model | Needs compiled wheels (works on macOS/Linux) |
| pandas, NumPy, SciPy | Data handling, sparse matrices | — |


## 13. Release plan and roadmap

| Phase | Scope | Status |
|---|---|---|
| v0.1 (2025-09-07) | ALS recommender, data loader, sample data | Done |
| v0.2 | requirements.txt, relative paths, CLI argument for the title | Planned |
| v1 | Flask UI (search + results), cached trained model | Proposed |


## 14. Open questions

- Should the trained model be saved (e.g. with `implicit`'s save/load) to avoid retraining on every run?


## 15. Acceptance and sign-off

| Role | Name | Decision | Date |
|---|---|---|---|
| Product owner | Hirav Kadikar | Approved (baseline of current build) | 2026-09-25 |
