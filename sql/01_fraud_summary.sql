-- 01. Overall Fraud Summary

SELECT
    class,
    COUNT(*) AS transaction_count,
    ROUND(AVG(amount)::numeric, 2) AS average_amount,
    ROUND(SUM(amount)::numeric, 2) AS total_amount,
    ROUND(MIN(amount)::numeric, 2) AS minimum_amount,
    ROUND(MAX(amount)::numeric, 2) AS maximum_amount
FROM transactions
GROUP BY class
ORDER BY class;