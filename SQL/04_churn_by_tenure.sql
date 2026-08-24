-- Churn by Tenure Group 
SELECT
    TenureGroup,

    COUNT(*) AS Total_Customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS Churned_Customers,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        )
        / COUNT(*),
        2
    ) AS Churn_Rate

FROM customers

GROUP BY TenureGroup

ORDER BY Churn_Rate DESC;

-- Average Tenure of churned
SELECT
    Churn,
    COUNT(*) AS Customers,
    ROUND(AVG(tenure), 2) AS Average_Tenure
FROM customers
GROUP BY Churn;
