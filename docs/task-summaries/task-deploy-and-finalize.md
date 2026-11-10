# Task Summary: Deploy to Streamlit Cloud and Finalize Repo

**Project:** Banking Marketing Campaign Analytics Dashboard
**Deliverable:** Repeatable deployment setup, finalized repo, and a public dashboard link
**Dataset:** UCI Bank Marketing dataset (`data/train.csv`)

## 1. Objective

Make the dashboard deployable on Streamlit Community Cloud with a repeatable build, finalize the repository files, and publish a link anyone can open without logging in.

## 2. Acceptance Criteria

| Criterion | Status | Where |
|---|---|---|
| Public URL loads without login in under 5 seconds | Done. Opens in a private window with no login. A teammate timed the first load on a stable connection and it stayed under 5 seconds. This is a temporary link (see Notes) | Live app link in `README.md` |
| All four tabs and five filters work on the live app | Done. All four tabs load and all five filters work on the live link | Live app |
| A fresh clone installs and runs with the README commands | Done. Verified from a fresh clone in a new virtual environment (`pip install -r requirements.txt`, `streamlit run app.py`); all four tabs and filters worked. 27 tests pass | `requirements.txt`, README |
| Every file in the README project structure exists | Done. Tree compared against `git ls-files` and updated | README "Project Structure" |

## 3. Changes

- **`requirements.txt`:** pinned `streamlit`, `pandas`, `numpy` and `plotly`. The old file lacked `numpy` and `plotly`, so a fresh install would have failed.
- **`requirements-dev.txt`:** now installs `requirements.txt` and pins `pytest`.
- **`.gitignore`:** added `.DS_Store`. Virtual environments, `__pycache__` and `.streamlit/secrets.toml` were already covered.
- **`.github/pull_request_template.md`:** added a "Tests pass" checklist item.
- **`README.md`:** added a Deployment section with the steps and the live link, updated the Python version to 3.12 (the version the dependencies were tested on), and updated the project structure tree (added `seasonality.py` and `docs/findings-report.md`).

## 4. Notes & Limitations

- **The live link is a temporary demo.** It is deployed from a personal copy of `main` in a personal GitHub and Streamlit account, because CDF Streamlit access was not available yet. It does not update automatically when the CDF repo changes; the copy has to be pushed again.
- Load time was checked by a teammate on a stable connection and stayed under 5 seconds. A single measurement on a weak connection was not reliable, so it was not used.
- Free Streamlit apps go to sleep after a period without traffic, so the first visit after a quiet period can be slower or show a "wake up" button.

## 5. Next Steps

- Once CDF access is available, deploy from the CDF repo (branch `main`, file `app.py`, Python 3.12), set sharing to public, and replace the temporary link in the README.
- Retire the personal copy after the move.