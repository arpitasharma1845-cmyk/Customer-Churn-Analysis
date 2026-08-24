-- final risk ranking

SELECT
    Contract,
    InternetService,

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
        ) / COUNT(*),
        2
    ) AS Churn_Rate,

    ROUND(SUM(RevenueAtRisk), 2) AS Revenue_At_Risk

FROM customers

GROUP BY
    Contract,
    InternetService

HAVING Churned_Customers > 0

ORDER BY Revenue_At_Risk DESC
LIMIT 10;