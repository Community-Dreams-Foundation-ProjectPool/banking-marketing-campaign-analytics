# Handover: Banking Marketing Campaign Analytics Dashboard

**Project:** Banking Marketing Campaign Analytics Dashboard (Community Dreams Foundation)
**Repository:** [Community-Dreams-Foundation-ProjectPool/banking-marketing-campaign-analytics](https://github.com/Community-Dreams-Foundation-ProjectPool/banking-marketing-campaign-analytics)
**Handover date:** 2026-11-20
**Prepared by:** Arshdeep Singh, Engineering Project Manager

This document tells the next owner what the project is, where everything is, how to check it works, and what to watch out for. Detailed results are in the [findings report](findings-report.md).

---

## 1. Summary

An interactive Streamlit dashboard that turns the public UCI Bank Marketing dataset (45,211 customers) into a tool for understanding term-deposit campaign performance: which channels, customer groups, contact patterns and months convert best.

**Current state**

- All functional requirements in the PRD are met.
- 4 tabs and 5 sidebar filters, with live KPI cards.
- 29 automated tests pass on Python 3.12 with the pinned versions in `requirements.txt`.
- Findings and methodology are written up in plain language in `docs/findings-report.md`.
- Every completed task has a summary in `docs/task-summaries/`.

---

## 2. Repository map

| Path | What it is |
|---|---|
| `app.py` | The Streamlit dashboard: sidebar filters, KPI cards and the four tabs |
| `data_prep.py` | Loads, cleans and validates the raw data. The app calls `data_prep.prepare()` once and caches the result |
| `seasonality.py` | Monthly contacts, conversions and conversion rate for the seasonality chart |
| `data/train.csv` | The raw UCI Bank Marketing dataset (semicolon-separated, about 4.6 MB). The only data file the project uses |
| `tests/` | 29 pytest tests: data preparation (15), dashboard numbers (7), seasonality (6), empty filters (1) |
| `docs/findings-report.md` | Plain-language findings, KPI definitions, data decisions and limitations |
| `docs/data-analysis-notes.md` | Notes from the initial data inspection and customer EDA |
| `docs/task-summaries/` | One summary per completed task: what changed, how it was checked, known limits |
| `docs/screenshots/` | One screenshot per dashboard tab |
| `notebooks/` | Exploration notebooks (Google Colab). **Not used by the app** |
| `requirements.txt` / `requirements-dev.txt` | Pinned app dependencies / app dependencies plus pytest |
| `CONTRIBUTING.md`, `.github/pull_request_template.md` | Branch and pull request workflow and checklist |

**Dashboard tabs**

| Tab | Shows |
|---|---|
| 👥 Demographics & Balances | Balance by job, outcomes by job, age and balance distributions, loans and credit default, monthly seasonality |
| 📞 Campaign Characteristics (EDA) | Conversion by contact method, previous outcome and number of contact attempts |
| 📊 Response Rates by Customer | Response rate by age group, occupation, education and marital status |
| 🧩 Customer Segments | Heatmap of any two characteristics, adjustable minimum segment size, top and bottom 10 segments with lift |

**Sidebar filters:** Occupation / Job, Age Group, Education Level, Contact Method, Previous Outcome.

---

## 3. How to run it locally

Python 3.12 is required. The pinned numpy 1.26.3 does not install on Python 3.13.

```bash
git clone https://github.com/Community-Dreams-Foundation-ProjectPool/banking-marketing-campaign-analytics.git
cd banking-marketing-campaign-analytics
python3.12 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
streamlit run app.py
```

The app needs no secrets, environment variables, database or external API. The data is included in the repository.

---

## 4. How to check it works

Run these checks after any change and after any new deployment.

1. **Tests:** `pytest` reports **29 passed**.
2. **Headline numbers.** With all five filters on "All", the KPI cards show:

   | Card | Expected |
   |---|---|
   | Filtered Customer Count | **45,211** |
   | Average Account Balance | **$1,362.27** |
   | Campaign Success / Conversion Rate | **11.70%** |

3. **Filtered case.** Set Contact Method = telephone and Previous Outcome = success. Expected: **114** customers, **65.79%** conversion.
4. **Empty filters.** Set Occupation = entrepreneur, Contact Method = unknown and Previous Outcome = other. Expected: count **0**, the other two cards show **"—"**, and the message "No customers match these filters" appears. No tab shows an error.
5. **Tabs.** Open all four tabs with filters on "All" and confirm every chart loads.

---

## 5. Data decisions

All preparation happens in `data_prep.py` at app start-up. Full reasoning is in section 3 of the findings report.

| Decision | What it means |
|---|---|
| **"unknown" is kept as its own value** | "unknown" means the bank did not record that field. Rows are never deleted or filled in with guesses, so totals always match the raw file |
| **`pdays = -1` is kept** | -1 means "never contacted before". The raw value is unchanged, and a `previously_contacted` (yes/no) column is added instead |
| **No cleaned CSV is stored** | The raw `data/train.csv` is the single source of truth. Cleaning runs in code every time |
| **Validation stops bad data** | The app stops with a clear error if a column is missing, a value is empty, the outcome is not yes or no, or the row count is not 45,211 |
| **Derived columns** | `age_group` (<25, 25-34, 35-49, 50-64, 65+), `converted` (1 or 0), `previously_contacted` (yes or no) |

If the dataset is ever replaced, update `EXPECTED_ROWS` in `data_prep.py` and the expected numbers in `tests/`.

---

## 6. Known limits

**Reading the results**

- **Association, not cause.** The dashboard shows which groups convert more, not why.
- **Descriptive only.** The dashboard describes past campaigns. It does not predict who will subscribe.
- **Small groups.** Customers aged under 25 (809) and 65+ (810), students (938) and the high-rate months (214 to 738 contacts each) have high but less stable rates.
- **"unknown" values.**

  | Filter | Unknown customers | Note |
  |---|---|---|
  | Occupation / Job | 288 (0.64%) | Job not recorded |
  | Education Level | 1,857 (4.11%) | Education not recorded |
  | Contact Method | 13,020 (28.80%) | Converts at only 4.07%. This reflects missing records, not a worse channel |
  | Previous Outcome | 36,959 (81.75%) | Mostly customers never contacted in an earlier campaign |

- **Months are pooled across years.** The month analysis combines the same month from every year in the data.
- **One bank, one period.** Results may not carry over to other banks, markets or times.

**Technical**

- **Notebook 01 has no saved outputs.** It was edited to use only `train.csv`, and its output cells were cleared. Run it again in Colab to restore them.
- **Streamlit deprecation.** The app uses `use_container_width`, which Streamlit plans to remove. It works today with the pinned version 1.64.0.
- **Pinned versions.** Upgrading Streamlit, pandas, numpy or plotly may need code changes. Run `pytest` and the checks in section 4 after any upgrade.

---

## 7. Suggested future work

| Priority | Item | Effort |
|---|---|---|
| High | Replace `use_container_width=True` with `width="stretch"` throughout `app.py` before upgrading Streamlit | Small |
| Medium | Add a sidebar note: "unknown = not recorded by the bank" | Small |
| Medium | Review and update the pinned dependency versions about every 6 months, then rerun all checks | Small |
| Low | Re-run notebook 01 in Colab and save it with outputs | Small |
| Low | Add a download button for the filtered data (CSV) | Small |
| Low | Show sample sizes next to rates on charts, to flag small groups | Medium |

---

## 8. Ownership and contributors

| Person (GitHub) | Area |
|---|---|
| Arshdeep Singh (Arsh13Singh) | Engineering Project Manager: planning, tickets, reviews and merges of all pull requests |
| Gaurav Patil (GP26902) | Dashboard code, Customer Segments tab, data prep module and tests, demographics and seasonality, findings report, deployment set-up, final clean-up |
| Keerthanaa Ellur (Kellur0) | Data inspection and preprocessing notebooks, customer EDA, data analysis notes |
| Prachi Sankhala (prachisankhala1003) | Campaign response-rate analysis |
| Iseet Panja (IseetPanja212) | Repository set-up |

**Contacts after handover**

- Repository maintainer: Arshdeep Singh
- Questions about the project history: Arshdeep Singh, EPM

---

## 9. Where to find more

| Need | Go to |
|---|---|
| Findings, KPI definitions, limitations | [findings-report.md](findings-report.md) |
| How each feature was built and checked | [task-summaries/](task-summaries/) |
| Initial data inspection and EDA | [data-analysis-notes.md](data-analysis-notes.md) and [notebooks/README.md](../notebooks/README.md) |
| Setup, structure and contributing | [README.md](../README.md) and [CONTRIBUTING.md](../CONTRIBUTING.md) |
