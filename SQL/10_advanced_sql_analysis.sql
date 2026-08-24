-- CTE function
USE customer_churn;

WITH churn_summary AS (

    SELECT
        Contract,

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
        ) AS Churn_Rate

    FROM customers

    GROUP BY Contract
)

SELECT *
FROM churn_summary;

-- Subquery
WITH churn_summary AS (

    SELECT
        Contract,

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
        ) AS Churn_Rate

    FROM customers

    GROUP BY Contract
)

SELECT *
FROM churn_summary
ORDER BY Churn_Rate DESC
LIMIT 1;

-- Customers paying above the average monthly charge
SELECT
    customerID,
    Contract,
    MonthlyCharges,
    Churn
FROM customers
WHERE MonthlyCharges >
(
    SELECT AVG(MonthlyCharges)
    FROM customers
);

-- risk category
SELECT
    customerID,
    Contract,
    tenure,
    MonthlyCharges,
    Churn,

    CASE
        WHEN Contract = 'Month-to-month'
             AND tenure <= 12
             AND MonthlyCharges >= 70
        THEN 'High Risk'

        WHEN Contract = 'Month-to-month'
             AND tenure <= 24
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS Risk_Category

FROM customers;

-- measure the risk
WITH customer_risk AS (

    SELECT
        customerID,
        Contract,
        tenure,
        MonthlyCharges,
        Churn,
        RevenueAtRisk,

        CASE
            WHEN Contract = 'Month-to-month'
                 AND tenure <= 12
                 AND MonthlyCharges >= 70
            THEN 'High Risk'

            WHEN Contract = 'Month-to-month'
                 AND tenure <= 24
            THEN 'Medium Risk'

            ELSE 'Low Risk'
        END AS Risk_Category

    FROM customers
)

SELECT
    Risk_Category,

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

FROM customer_risk

GROUP BY Risk_Category

ORDER BY Churn_Rate DESC;


-- WINDOW FUNCTION
WITH contract_churn AS (

    SELECT
        Contract,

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
        ) AS Churn_Rate

    FROM customers

    GROUP BY Contract
)

SELECT
    Contract,
    Total_Customers,
    Churned_Customers,
    Churn_Rate,

    RANK() OVER (
        ORDER BY Churn_Rate DESC
    ) AS Churn_Rank

FROM contract_churn;

-- Rank revenue-risk segments
WITH segment_risk AS (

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
            SUM(RevenueAtRisk),
            2
        ) AS Revenue_At_Risk

    FROM customers

    GROUP BY
        Contract,
        InternetService
)

SELECT
    Contract,
    InternetService,
    Total_Customers,
    Churned_Customers,
    Revenue_At_Risk,

    RANK() OVER (
        ORDER BY Revenue_At_Risk DESC
    ) AS Revenue_Risk_Rank

FROM segment_risk
ORDER BY Revenue_Risk_Rank;

-- Comparision
WITH contract_churn AS (

    SELECT
        Contract,

        COUNT(*) AS Total_Customers,

        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) AS Churned_Customers,

        100.0 *
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*) AS Churn_Rate

    FROM customers

    GROUP BY Contract
),

overall AS (

    SELECT
        100.0 *
        SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*) AS Overall_Churn_Rate

    FROM customers
)

SELECT
    c.Contract,
    c.Total_Customers,
    c.Churned_Customers,
    ROUND(c.Churn_Rate, 2) AS Churn_Rate,
    ROUND(o.Overall_Churn_Rate, 2) AS Overall_Churn_Rate,

    ROUND(
        c.Churn_Rate - o.Overall_Churn_Rate,
        2
    ) AS Difference_From_Average

FROM contract_churn c
CROSS JOIN overall o

ORDER BY Difference_From_Average DESC;


