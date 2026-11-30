# Problem Framing — Multi-Store Retail Demand Forecasting

## 1.1 Business question
How many units of each product family will each store sell on each of the
next 28 days?

## Stakeholder
- **Primary:** Supply-chain / inventory planning manager
- **Secondary:** Store managers (staffing, shelf space), Finance (cash tied up in inventory)

## Decision the forecast drives
Weekly replenishment orders for every store x product family.
The planner reviews the forecast every Monday and places orders for the coming weeks.

## Why it matters (cost of being wrong)
- **Over-forecast:** excess stock, spoilage of perishables, cash tied up
- **Under-forecast:** empty shelves, lost sales, unhappy customers
- Open question: which error is more expensive for perishables vs dry goods? (feeds metric choice in 1.2)

## Unit of analysis (forecast target)
- One row = store x product family x date
- Target = units sold (daily)
- Output = point forecast + prediction interval

## How the forecast will be used
- Refreshed weekly (Monday) as a table the planner can filter by store and family
- Planner needs to understand *why* a forecast changed (drivers), not just the number

## In scope
- All stores and product families in the dataset
- Daily forecasts, 28-day horizon (confirmed in 1.2)

## Out of scope
- Item-level (SKU) forecasts
- Price or promotion optimisation
- Forecasts for stores that open in the future

## Open questions (resolved in 1.2-1.4)
- [x] Horizon and refresh cadence confirmed
- [x] Success metric and target improvement over baseline
- [ ] Baseline definition
- [ ] Constraints (compute, data freshness, ethics/privacy)

## 1.2 Horizon, granularity and success metrics

### Forecast setup
- **Horizon:** 28 days ahead (four weekly ordering cycles)
- **Granularity:** store x product family x day
- **Refresh:** weekly, every Monday, using data through Sunday
- **Output:** point forecast + 80% prediction interval

### Metrics
- **Primary: WAPE** = sum(|actual - forecast|) / sum(actual)
  Volume-weighted, handles zero-sales days, reads as "% of units missed".
- **Secondary: MASE** = model MAE / seasonal-naive MAE (lag 7)
  Below 1.0 means we beat the baseline; comparable across series.
- **Bias** = sum(forecast - actual) / sum(actual)
  Positive = over-forecasting (spoilage), negative = under (stockouts).
- **Interval coverage:** share of actuals inside the 80% interval
  (target 75-85%).
- **Not used: MAPE** (undefined when actual = 0; small series dominate).

### Targets (confirmed once the baseline is scored)
- WAPE at least 15% lower than the seasonal-naive baseline
- MASE below 1.0 for at least 80% of store-family series
- Absolute bias within 3%

## 1.3 Baseline and "good enough" bar

### Baseline: seasonal-naive (season = 7 days)
- Forecast for each day = actual sales on the same weekday in the most
  recent week before the forecast date (`src/baseline.py`).
- Why: grocery demand has a strong weekly pattern; zero parameters; it is
  the forecast a planner could build in a spreadsheet.

### Good-enough bar (scored on the final 28-day hold-out)
- WAPE at least 15% lower than seasonal-naive
- MASE below 1.0 for at least 80% of store-family series
- Absolute bias within 3%
- If no model clears the bar, recommend the baseline and document why;
  that is a valid result, not a failure.


## 1.4 Constraints, risks and ethics

### Operational constraints
- **Refresh cadence:** weekly (Monday); full pipeline must finish in
  under 30 minutes on a laptop (Apple Silicon, no GPU).
- **Data latency:** forecasts use data through the prior Sunday only.
  No feature may use information not known at the forecast date.
- **Explainability:** planner must see what drives each forecast
  (SHAP in Stage 8), not just a number.
- **Reproducibility:** fixed seeds, locked dependencies (`uv.lock`),
  raw data versioned with DVC.

### Known data events (verify in Stage 2)
- Public-sector wages paid on the 15th and last day of each month
  (possible sales spikes).
- April 2016 earthquake in Ecuador distorted sales for several weeks.
- National and local holidays, including transferred holidays.
- Oil price matters (Ecuador's economy is oil-dependent).

### Ethics, privacy and licensing
- Data is aggregated by store and product family; no personal data.
- Use per the Kaggle competition rules; raw data is not committed to
  GitHub (DVC + `.gitignore`); the repo links to the source instead.

### Out-of-scope risks (noted for the write-up)
- Shocks not in history (pandemics, new competitors) cannot be forecast.
- Store openings and closures need manual overrides.