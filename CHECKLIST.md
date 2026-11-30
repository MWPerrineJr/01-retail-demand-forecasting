# Multi-Store Retail Demand Forecasting: Build Plan & Checklist

**Type:** Time series forecasting | **Domain:** Retail / grocery | **MLOps phase practiced:** Phase 1 — MLflow + DVC  
**Estimated effort:** 72 hours at 3 hrs/weekday | **Start:** Tue Dec 01, 2026 | **Target completion:** Tue Jan 05, 2027

## Project brief

- **Problem:** A grocery chain over- and under-stocks because store managers forecast by gut feel. Build a 28-day daily sales forecast per store × product family so the supply-chain team can set orders.
- **Stakeholder:** Supply-chain / inventory planning manager
- **Success metric:** WAPE (primary) and MASE across all series; bias (over/under) reported separately
- **Baseline:** Seasonal-naïve (same weekday last week) — every model must beat it
- **Deliverables:** Forecasting pipeline in `src/`, MLflow experiment history, DVC-tracked data, Streamlit forecast explorer, written forecast memo
- **Key risks:** Leakage via random splits or future-known features; holiday/earthquake anomalies; thousands of series → compute time
- **Tech stack:** pandas/polars, statsmodels, statsforecast, LightGBM, MLflow, DVC, Streamlit, Evidently | R: tidyverse, tsibble, fable, modeltime

### Dataset options (final choice made in Stage 2)

1. **Corporación Favorita Store Sales** (Kaggle) — ~3M rows, 54 stores × 33 families, with oil prices, holidays, transactions. *Recommended: right size, rich external drivers.*
2. **M5 Forecasting – Walmart** (Kaggle) — ~30K item series, hierarchical; bigger and harder.
3. **Rossmann Store Sales** (Kaggle) — 1,115 stores, promos, competition data; simpler.

## Schedule

| Stage | Hours | Target finish |
|---|---|---|
| 1. Problem framing | 3 | Tue Dec 01, 2026 |
| 2. Data collection | 5 | Thu Dec 03, 2026 |
| 3. Cleaning | 6 | Mon Dec 07, 2026 |
| 4. EDA | 8 | Thu Dec 10, 2026 |
| 5. Feature engineering | 8 | Mon Dec 14, 2026 |
| 6. Modeling | 12 | Fri Dec 18, 2026 |
| 7. Evaluation | 6 | Tue Dec 22, 2026 |
| 8. Interpretation | 4 | Thu Dec 24, 2026 |
| 9. Deployment | 8 | Tue Dec 29, 2026 |
| 10. Monitoring | 4 | Thu Dec 31, 2026 |
| 11. Write-up & storytelling | 4 | Mon Jan 04, 2027 |
| 12. Portfolio packaging | 4 | Tue Jan 05, 2027 |
| **Total** | **72** | **Tue Jan 05, 2027** |

## Repo structure

```
01-retail-demand-forecasting/
├── README.md
├── CHECKLIST.md
├── data/ (raw/, processed/ — gitignored, DVC-tracked)
├── docs/ (data_card.md, analysis notes)
├── notebooks/ (python/, r/)
├── src/
├── tests/
├── app/
├── models/
├── reports/figures/
├── pyproject.toml / renv.lock
├── Dockerfile
└── Makefile
```

## Checklist

### 1. Problem framing  _(≈3 h · target Tue Dec 01, 2026)_
- [x] Write business question, stakeholder, decision the forecast drives
- [x] Define horizon (28 days), granularity (store × family × day), WAPE/MASE targets
- [x] Define seasonal-naïve baseline and the 'good enough' bar (e.g. ≥15% WAPE improvement)
- [ ] Note constraints: forecast refresh cadence, compute budget
- [ ] Stage 1 committed to Git

### 2. Data collection  _(≈5 h · target Thu Dec 03, 2026)_
- [ ] Choose dataset (Favorita recommended); record source + license in `docs/data_card.md`
- [ ] Download to `data/raw/` untouched; `dvc init` + `dvc add data/raw`
- [ ] Write data dictionary for every table (sales, stores, oil, holidays, transactions)
- [ ] Load in Python (pandas) and R (readr) and confirm row counts match
- [ ] Stage 2 committed to Git

### 3. Cleaning  _(≈6 h · target Mon Dec 07, 2026)_
- [ ] Fix dtypes (dates, categoricals); check for missing dates per series and fill gaps explicitly
- [ ] Handle missing oil prices (forward-fill, documented why)
- [ ] Flag zero-sales stretches (store closed vs true zero demand) and the 2016 earthquake period
- [ ] Cleaning log in `reports/cleaning_log.md`; pandera schema checks pass
- [ ] Stage 3 committed to Git

### 4. EDA  _(≈8 h · target Thu Dec 10, 2026)_
- [ ] Plot total and per-family sales over time; decompose trend/seasonality (STL)
- [ ] Weekly + yearly seasonality, holiday and promo effects, paycheck-day effect
- [ ] Check stationarity (ADF/KPSS) on representative series
- [ ] Correlation of sales with oil price and transactions — flag leakage suspects (transactions is NOT known in future)
- [ ] Write 3–5 insights in `reports/eda_insights.md`
- [ ] Stage 4 committed to Git

### 5. Feature engineering  _(≈8 h · target Mon Dec 14, 2026)_
- [ ] Calendar features: day-of-week, month, payday, holiday flags
- [ ] Lag features (7, 14, 28) and rolling means/stds — computed only from the past
- [ ] Promo and store metadata encodings inside a sklearn `Pipeline` / tidymodels `recipe`
- [ ] Unit test: no feature uses information after the forecast origin
- [ ] Stage 5 committed to Git

### 6. Modeling  _(≈12 h · target Fri Dec 18, 2026)_
- [ ] Score seasonal-naïve baseline and log to MLflow
- [ ] Statistical models: ETS / AutoARIMA via statsforecast (fable in R)
- [ ] Global LightGBM model across all series (modeltime in R)
- [ ] Tune LightGBM with Optuna; log every run, params and artifacts in MLflow
- [ ] Optional: simple ensemble of best stat + ML model
- [ ] Stage 6 committed to Git

### 7. Evaluation  _(≈6 h · target Tue Dec 22, 2026)_
- [ ] Walk-forward (rolling-origin) cross-validation with 3+ folds
- [ ] Final hold-out = last 28 days, scored ONCE
- [ ] Error analysis by store type, family, and holiday vs non-holiday
- [ ] Prediction intervals (quantile LightGBM or conformal) and their coverage
- [ ] Stage 7 committed to Git

### 8. Interpretation  _(≈4 h · target Thu Dec 24, 2026)_
- [ ] SHAP global importance for the LightGBM model
- [ ] SHAP local explanation for 2–3 interesting store/day forecasts
- [ ] Plain-English summary of what drives demand
- [ ] Stage 8 committed to Git

### 9. Deployment  _(≈8 h · target Tue Dec 29, 2026)_
- [ ] Persist best model with version tag; register in MLflow model registry
- [ ] Streamlit app: pick store/family → history, forecast, intervals, drivers
- [ ] Dockerfile builds and runs the app locally
- [ ] Deploy demo to Streamlit Community Cloud or Hugging Face Spaces
- [ ] Stage 9 committed to Git

### 10. Monitoring  _(≈4 h · target Thu Dec 31, 2026)_
- [ ] Evidently data-drift report comparing training vs latest weeks
- [ ] Track forecast error weekly; define retraining trigger (e.g. WAPE degrades >10%)
- [ ] Stage 10 committed to Git

### 11. Write-up & storytelling  _(≈4 h · target Mon Jan 04, 2027)_
- [ ] Executive summary: accuracy gain vs baseline in inventory terms
- [ ] Recommendations for ordering; limitations (new products, shocks) + next steps
- [ ] Stage 11 committed to Git

### 12. Portfolio packaging  _(≈4 h · target Tue Jan 05, 2027)_
- [ ] README: hook, problem, data, approach, results vs baseline, insights, demo link + screenshot, how to run, stack, limitations
- [ ] Resume bullet(s): action + method + measurable result
- [ ] LinkedIn post drafted (draft only — not posted)
- [ ] Interview script: 60-sec pitch, 5-min deep dive, 5 likely Q&As
- [ ] Repo made public on GitHub (MWPerrineJr) and pinned

### Senior practices (checked throughout)
- [ ] Repo initialised with `uv init`; `pyproject.toml` + `renv.lock` committed
- [x] `.gitignore` covers `data/`, `.env`, `mlruns/`, `models/*.pkl`
- [ ] Global seed fixed (`SEED = 42`) in Python and R
- [ ] `ruff` + `black` clean; R code follows tidyverse style (`styler`)
- [ ] `pytest` / `testthat` suites pass (data checks + key functions)
- [ ] Logic lives in `src/` modules; notebooks only call functions
- [ ] Git commit at the end of every stage with a clear message
- [ ] `Makefile` targets: `data`, `train`, `evaluate`, `app`, `test`

---
_Schedule assumes 3 focused hours per weekday, excluding Dec 25, Jan 1, MLK Day and Presidents' Day. Dates shift if a stage runs long; update this file as stages finish._
