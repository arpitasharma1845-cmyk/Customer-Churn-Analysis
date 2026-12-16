# Telecom churn | Who should a retention team review first?

**Arpita Sharma** · SQL, Python, Excel and Power BI

A retention team can review only one in five accounts. Would a statistical ranking identify more departures than a simple contract rule? In a historical test of 1,409 accounts, logistic regression surfaced **186 departures versus 139** for the rule. Both lists contained 282 accounts.

[Download the interactive dashboard](reports/dashboard.html) and open the saved file in a browser. It works offline. The contract filter controls the historical snapshot. The capacity selector compares rankings across all contracts. The pilot calculator uses separate, editable assumptions.

![Dashboard showing churn by tenure, targeting precision and pilot economics](reports/preview.png)

## Business recommendation

Start with an onboarding experiment for new month-to-month customers. Accounts on these contracts with 0–12 months of tenure accounted for **1,024 of 1,869 exits** (54.8%). Within this segment, 1,024 of 1,994 customers left (51.4%). These two percentages answer different questions.

The 970 remaining accounts in that segment are a historical count. Their current eligibility and contact permissions would need verification. The data cannot tell us why people left or who would respond to an offer.

## Ranking performance

The [capacity analysis](reports/capacity.csv) compares two rankings at six review budgets. The simple rule reviews month-to-month accounts first and then prioritizes shorter tenure. Ties follow the seeded test shuffle.

| Measure | Logistic regression | Contract and tenure |
|---|---:|---:|
| ROC AUC across all test accounts | 0.840 | 0.750 |
| Departures in top 282 | 186 | 139 |
| Precision at 20% capacity | 66.0% | 49.3% |
| Share of 374 departures captured | 49.7% | 37.2% |
| Precision relative to random review | 2.48× | 1.86× |

The primary split uses seed 42. Across [20 stratified splits](reports/sensitivity.csv), model AUC ranged from 0.831 to 0.863, with a median of 0.851. At the same capacity, the model found 20–52 more departures than the rule on each split. These samples overlap, so the range describes split sensitivity and is not a confidence interval.

## What the data supports

- **Source.** The [cleaned CSV](Excel/Customer-Churn_Cleaned.csv) contains 7,043 unique customer records and 1,869 positive labels (26.54%). It has no observation dates or explicit forecast window. The source currency is unspecified.
- **Revenue.** Monthly charges associated with departed customers total 139,130.85. This is descriptive exposure. Recovery depends on intervention effectiveness, cost and duration. Annualizing these charges would assume 12 months of continued service.
- **SQL.** [Segment query](SQL/retention_segments.sql) groups by contract and tenure, preserves zero-exit cells and computes each group's share of exits with a window function. [Results](reports/segments.csv) reconcile to the source totals.
- **Model.** Sort by customer ID, split within each label into 5,634 train and 1,409 test rows, then fit preprocessing on training rows. A NumPy logistic regression uses one-hot contract, billing and service fields, standardized tenure, log tenure and monthly charges. Newton updates minimize summed log loss with unit L2 regularization and an unpenalized intercept.
- **Leakage.** The feature list excludes IDs, demographics, the outcome, both outcome-derived revenue columns, cumulative charges and precomputed bands. The 11 zero-tenure rows remain in the snapshot. A production team would need timestamps to verify that tenure and services were measured before the prediction window.
- **Probability quality.** Holdout Brier score was 0.137 versus 0.195 for a constant training prevalence. Lower is better. Check calibration on a later cohort before using probabilities for financial forecasts.

## Pilot design and economics

1. Build dated monthly snapshots. Score only eligible active customers with information available at the cutoff. Freeze the model and evaluate it against departures during the following 90 days on a later cohort.
2. Within eligible high-risk accounts, randomly assign customers 1:1 to an onboarding call or usual service. Keep assignment fixed. Estimate sample size from the observed control rate and minimum commercially useful effect before launch.
3. Compare 90-day retention by original assignment, including unanswered calls. Report the percentage-point difference and a 95% confidence interval. Track complaints, opt-outs, discounts and service costs. Investigate differences in performance across customer groups before scaling.
4. For 1,000 contacted customers, assume a cost of 4 per contact and 120 in incremental contribution margin per extra retained account over 90 days. Break-even is 4 ÷ 120 = 3.33 percentage points. A hypothetical 5-point gain yields 50 × 120 − 1,000 × 4 = 2,000. These are illustrative assumptions. No campaign was run.
5. Scale only if the lower confidence bound exceeds break-even and guardrails are met. Monitor monthly feature drift, missing values, precision at capacity and realized net contribution as labels mature.

## Reproduce locally

Use Python 3.12 in a virtual environment from the repository root. SQLite runs in memory through Python's standard library.

```sh
python -m pip install -r requirements.txt
python retention.py
python sensitivity.py
python -m unittest -v
```

The first script rebuilds the dashboard, SQL table, capacity comparison and [metrics JSON](reports/metrics.json). The second repeats evaluation for seeds 42 through 61. The tests verify source integrity, feature exclusions, split separation, tied ranks and reference results. The screenshot is a static preview.

## Original analytical work

[Excel workbook](Excel/Telco-Customer-Churn_Analysis.xlsx) · [Power BI report](PoweBI/churn%20customer%20dashboard.pbix) · [Exploratory notebook](Python/01_customer_churn_eda.ipynb) · [SQL library](SQL/)

The original workbook, notebook and Power BI report cover descriptive analysis. The new Python workflow generates the ranking and offline dashboard separately. The optional exploratory notebook also requires Matplotlib and Jupyter.
