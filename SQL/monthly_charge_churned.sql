USE customer_churn;

-- Churn by Monthly Charge Group

SELECT
    MonthlyChargeGroup,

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

    ROUND(
        SUM(RevenueAtRisk),
        2
    ) AS Revenue_At_Risk

FROM customers

GROUP BY MonthlyChargeGroup

ORDER BY Churn_Rate DESC;


SELECT
    Churn,

    COUNT(*) AS Customers,

    ROUND(AVG(MonthlyCharges), 2) AS Average_Monthly_Charges,

    ROUND(AVG(TotalCharges), 2) AS Average_Total_Charges

FROM customers

GROUP BY Churn;