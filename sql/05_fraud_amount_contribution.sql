
-- 05. Fraud Amount Contribution by Category
-- Purpose: Analyse the financial value of fraud in each amount category.

SELECT
    CASE
        WHEN amount < 50 THEN 'Below 50'
        WHEN amount < 100 THEN '50-99'
        WHEN amount < 500 THEN '100-499'
        WHEN amount < 1000 THEN '500-999'
        ELSE '1000 and above'
    END AS amount_category,

    COUNT(*) AS fraud_count,

    ROUND(SUM(amount)::numeric, 2) AS total_fraud_amount,

    ROUND(AVG(amount)::numeric, 2) AS average_fraud_amount

FROM transactions
WHERE class = 1
GROUP BY amount_category
ORDER BY total_fraud_amount DESC;
