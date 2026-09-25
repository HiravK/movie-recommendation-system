# Session Handover — Movie Recommendation System (MovieLens + ALS)

| Field | Value |
|---|---|
| Document ID | MOVREC-HANDOVER |
| Project | Movie Recommendation System (MovieLens + ALS) |
| Repository | [`HiravK/movie-recommendation-system`](https://github.com/HiravK/movie-recommendation-system) |
| Version | 1.0 |
| Status | Approved — living document |
| Owner | Hirav Kadikar |
| Classification | Public |
| Last updated | 2026-09-25 |

> **Purpose:** Lets the next person (or AI session) pick up the work cold: what exists, what state it is in, what is unfinished, and exactly what to do next.


## 1. Handover summary

| Item | Detail |
|---|---|
| Handover date | 2026-09-25 |
| Handed over by | Hirav Kadikar |
| Repository state | `main` @ `3a27438` — 4 commits, last change 2025-09-12 |
| Overall status | Prototype — recommendation engine works from the command line; web app not built |
| Live URL | — |
| Health | Amber — core model works; project unfinished |


## 2. Current state (plain English)

The ALS recommender works from the terminal with the full MovieLens dataset. The Flask app, requirements file and
portable paths were never completed, and the README contains a pasted AI-assistant reply at the end. No work in progress.


## 3. What is done

- ALS training on MovieLens and similar-movie lookup
- Data loader with sample fallback
- Large file removed from history; sample data added


## 4. In progress / partially done

- Nothing (Flask app planned).


## 5. Known issues and bugs

| # | Issue | Impact | Suggested fix |
|---|---|---|---|
| 1 | Hard-coded absolute data path | Fails on any other machine | Use the path of the script / load_data() |
| 2 | Empty requirements.txt | Setup unclear | List pandas, numpy, scipy, implicit |
| 3 | app.py and routes.py empty | README's web app does not exist | Build or remove from README |
| 4 | Model retrains on every import | Slow start | Save/load the model |
| 5 | First substring match used | Wrong film for ambiguous titles | Let the user choose among matches |


## 6. Next steps (prioritised)

1. Fix paths and requirements.
1. Cache the trained model.
1. Build a minimal Flask page (search box → results).


## 7. How to resume work in 10 minutes

```bash
git clone https://github.com/HiravK/movie-recommendation-system.git
cd movie-recommendation-system
python -m venv .venv && source .venv/bin/activate
pip install pandas numpy scipy implicit
# download ml-32m.zip, unzip ratings.csv into data/
# edit data_path at the top of app/recommender.py to point at ./data
python app/recommender.py
```


## 8. Access, accounts and secrets

Secrets are **never** stored in this repository. The table lists where each credential lives, not its value.

| System | What you need | Where it lives |
|---|---|---|
| GitHub HiravK/movie-recommendation-system | Write | GitHub |
| MovieLens dataset | Free download | grouplens.org |


## 9. Gotchas and tribal knowledge

_None recorded._


## 10. Key files to read first

| File | Why |
|---|---|
| `app/recommender.py` | All model logic |


## 11. Recent history

```text
2025-09-12  3a27438  Update
2025-09-08  e3cb411  Update README.md
2025-09-07  10e7265  Fix large file issue: Remove large ratings.csv, add sample data and README
2025-09-07  0b04d12  Initial commit: Movie recommendation system with Flask app and collaborative filtering
```


## 12. Handover checklist

- [ ] Repository builds from a clean clone using the README steps
- [ ] Environment variables documented in the README / runbook
- [ ] Open risks recorded in the risk register
- [ ] Next steps above agreed with the product owner
- [ ] Access to hosting / third-party accounts transferred or shared
