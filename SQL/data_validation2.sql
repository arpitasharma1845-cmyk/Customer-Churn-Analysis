USE customer_churn;


-- KPI 1: Total Customers
SELECT 
    COUNT(*) AS Total_Customers
FROM customers;


-- KPI 2: Churned Customers
SELECT
    COUNT(*) AS Churned_Customers
FROM customers
WHERE Churn = 'Yes';


-- KPI 3: Churn Rate
SELECT
    ROUND(
        100.0 * SUM(
            CASE 
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS Churn_Rate
FROM customers;


-- KPI 4: Monthly Revenue from Active Customers
SELECT
    ROUND(
        SUM(MonthlyCharges),
        2
    ) AS Monthly_Revenue
FROM customers
WHERE Churn = 'No';


-- KPI 5: Average Customer Tenure
SELECT
    ROUND(
        AVG(tenure),
        2
    ) AS Average_Tenure_Months
FROM customers;


-- KPI 6: Revenue at Risk
SELECT
    ROUND(
        SUM(RevenueAtRisk),
        2
    ) AS Revenue_At_Risk
FROM customers;


-- KPI 7: Annual Revenue at Risk
SELECT
    ROUND(
        SUM(AnnualRevenueAtRisk),
        2
    ) AS Annual_Revenue_At_Risk
FROM customers;

 -- All in one
SELECT
    COUNT(*) AS Total_Customers,

    SUM(CASE 
        WHEN Churn = 'Yes' THEN 1 
        ELSE 0 
    END) AS Churned_Customers,

    ROUND(
        100.0 * SUM(CASE 
            WHEN Churn = 'Yes' THEN 1 
            ELSE 0 
        END) / COUNT(*),
        2
    ) AS Churn_Rate,

    ROUND(
        SUM(CASE 
            WHEN Churn = 'No' THEN MonthlyCharges 
            ELSE 0 
        END),
        2
    ) AS Monthly_Revenue,

    ROUND(AVG(tenure), 2) AS Average_Tenure,

    ROUND(
        SUM(RevenueAtRisk),
        2
    ) AS Revenue_At_Risk,

    ROUND(
        SUM(AnnualRevenueAtRisk),
        2
    ) AS Annual_Revenue_At_Risk

FROM customers;

