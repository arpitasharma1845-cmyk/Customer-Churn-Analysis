-- Revenue at Risk by Segment
-- contract

SELECT
    Contract,

    COUNT(*) AS Total_Customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS Churned_Customers,

    ROUND(SUM(RevenueAtRisk), 2) AS Revenue_At_Risk,

    ROUND(SUM(AnnualRevenueAtRisk), 2) AS Annual_Revenue_At_Risk

FROM customers

GROUP BY Contract

ORDER BY Revenue_At_Risk DESC;

-- Revenue at Risk by Internet Service

SELECT
    InternetService,

    COUNT(*) AS Total_Customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS Churned_Customers,

    ROUND(SUM(RevenueAtRisk), 2) AS Revenue_At_Risk,

    ROUND(SUM(AnnualRevenueAtRisk), 2) AS Annual_Revenue_At_Risk

FROM customers

GROUP BY InternetService

ORDER BY Revenue_At_Risk DESC;