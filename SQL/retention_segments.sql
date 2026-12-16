-- SQLite. Aggregate in cents. Zero-churn segments must remain visible.
WITH segments AS (
  SELECT Contract AS contract, TenureGroup AS band,
         COUNT(*) AS accounts,
         SUM(CASE WHEN Churn='Yes' THEN 1 ELSE 0 END) AS exits,
         SUM(CASE WHEN Churn='Yes' THEN ROUND(MonthlyCharges*100) ELSE 0 END) AS exit_cents,
         SUM(CASE WHEN Churn='No' THEN ROUND(MonthlyCharges*100) ELSE 0 END) AS active_cents
  FROM customers
  GROUP BY Contract, TenureGroup
)
SELECT contract, band, accounts, exits, accounts-exits AS active,
       ROUND(100.0*exits/accounts,2) AS churn_pct,
       ROUND(100.0*exits/SUM(exits) OVER (),2) AS share_of_exits_pct,
       exit_cents/100.0 AS exit_charges, active_cents/100.0 AS active_charges
FROM segments
ORDER BY exits DESC, contract, band;
