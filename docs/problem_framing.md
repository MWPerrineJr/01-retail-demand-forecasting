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
- [ ] Horizon and refresh cadence confirmed
- [ ] Success metric and target improvement over baseline
- [ ] Baseline definition
- [ ] Constraints (compute, data freshness, ethics/privacy)
