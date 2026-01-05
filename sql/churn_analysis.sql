-- Calculating Overall churn rate
SELECT 
    ROUND(AVG(churn) * 100, 2) AS churn_rate
FROM customers;

-- Calculating Churn by contract type
SELECT 
    contract,
    ROUND(AVG(churn) * 100, 2) AS churn_rate
FROM customers
GROUP BY contract;

-- Calculating High revenue churn
SELECT 
    churn,
    AVG(monthlycharges) AS avg_monthly_charges
FROM customers
GROUP BY churn;

-- Please note that the sql analysis is optional but can be still relevant for other applications.
-- Depemding on the future of this project the connected application can either leverage python or sql for results.