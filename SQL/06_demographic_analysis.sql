-- Gender Analysis
SELECT
    gender,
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

GROUP BY gender

ORDER BY Churn_Rate DESC;


-- SeniorCitizen Analysis
SELECT
    SeniorCitizen,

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

GROUP BY SeniorCitizen

ORDER BY Churn_Rate DESC;
 
-- Partner Analysis
SELECT
    Partner,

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

GROUP BY Partner

ORDER BY Churn_Rate DESC;

-- Dependents analysis
SELECT
    Dependents,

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

GROUP BY Dependents

ORDER BY Churn_Rate DESC;


-- Advanced demographic analysis
SELECT
    Partner,
    Dependents,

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
    Partner,
    Dependents

ORDER BY Churn_Rate DESC;





