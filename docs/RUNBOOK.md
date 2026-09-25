# Operations Runbook — Movie Recommendation System (MovieLens + ALS)

| Field | Value |
|---|---|
| Document ID | MOVREC-RUNBOOK |
| Project | Movie Recommendation System (MovieLens + ALS) |
| Repository | [`HiravK/movie-recommendation-system`](https://github.com/HiravK/movie-recommendation-system) |
| Version | 1.0 |
| Status | Approved — living document |
| Owner | Hirav Kadikar |
| Classification | Public |
| Last updated | 2026-09-25 |

> **Purpose:** Step-by-step instructions to set up, deploy, operate, monitor, recover and support the system.


## 1. Service overview

| Item | Detail |
|---|---|
| Service | Movie Recommendation System (MovieLens + ALS) |
| Hosting | Not deployed — runs locally |
| Live URL | — |
| Owner / on-call | Hirav Kadikar |
| Criticality | Low — non-revenue critical |
| Target availability | Best effort (no contractual SLA) |


## 2. Environments

| Environment | Where | Notes |
|---|---|---|
| Local | Terminal | Python 3.10+ with implicit installed |


## 3. Local setup


### Prerequisites

- Python 3.10+
- ~4 GB free RAM for the full dataset
- MovieLens ML-32M from https://grouplens.org/datasets/movielens/32m/


### Steps

```bash
git clone https://github.com/HiravK/movie-recommendation-system.git
cd movie-recommendation-system
python -m venv .venv && source .venv/bin/activate
pip install pandas numpy scipy implicit
# download ml-32m.zip, unzip ratings.csv into data/
# edit data_path at the top of app/recommender.py to point at ./data
python app/recommender.py
```


## 4. Configuration and secrets

No configuration required.


## 5. Build and release

_Not deployed._


## 6. Rollback

1. Revert the offending commit on the default branch (`git revert <sha>`) and push; the host redeploys the previous good state.
1. If the host keeps previous deployments (e.g. Vercel/Netlify), promote the last good deployment from the dashboard for an instant rollback.


## 7. Monitoring and logging

No monitoring is configured. Minimum recommendation: an uptime check on the live URL and error alerts from the host.


## 8. Backup and disaster recovery

Source code is the only asset and is backed up by GitHub. Re-deploying from the default branch fully restores the service.

| Metric | Target |
|---|---|
| RPO (max data loss) | 0 — code is in Git |
| RTO (max downtime) | < 1 hour — redeploy from Git |


## 9. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| FileNotFoundError on start | Absolute path /Users/hiravkadikar/... in recommender.py | Point data_path to ./data |
| pip install -r requirements.txt does nothing | File is empty | Install pandas numpy scipy implicit |
| MemoryError | Full dataset on a small machine | Use a subset of ratings |


## 10. Incident response

1. **Detect** — alert, user report or failed check.
1. **Triage** — confirm impact; classify: SEV1 (site down / data exposed), SEV2 (major feature broken), SEV3 (minor).
1. **Mitigate** — roll back (section 6) before debugging if users are affected.
1. **Fix** — reproduce locally, patch on a branch, test, deploy.
1. **Review** — write a short blameless post-mortem: timeline, root cause, actions; add new risks to the risk register.


## 11. Routine maintenance

- Monthly: update dependencies and re-run the test plan.
- Quarterly: rotate secrets and review access.
- Per release: update CHANGELOG.md and the session handover.
