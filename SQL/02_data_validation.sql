SELECT * FROM customer_churn.customers;SELECT COUNT(*) AS total_rows
FROM customers;
SELECT *
FROM customers
LIMIT 10;
SELECT
    SUM(customerID IS NULL) AS customerID_nulls,
    SUM(gender IS NULL) AS gender_nulls,
    SUM(tenure IS NULL) AS tenure_nulls,
    SUM(MonthlyCharges IS NULL) AS monthlycharges_nulls,
    SUM(TotalCharges IS NULL) AS totalcharges_nulls,
    SUM(Churn IS NULL) AS churn_nulls
FROM customers;

#Duplicate check
SELECT
    customerID,
    COUNT(*) AS count
FROM customers
GROUP BY customerID
HAVING COUNT(*) > 1;

#Total customers
SELECT COUNT(*) AS Total_Customers
FROM customers;

#Total Churned customers
SELECT
    COUNT(*) AS Churned_Customers
FROM customers
WHERE Churn = 'Yes';

#Churn Rate
SELECT
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS Churn_Rate
FROM customers;