
-- 06. Fraud Concentration by Elapsed Hour
-- Purpose: Find the hours with the highest number of fraudulent transactions.

SELECT
    FLOOR(transaction_time / 3600) AS elapsed_hour,

    COUNT(*) AS fraud_transactions,

    ROUND(SUM(amount)::numeric, 2) AS total_fraud_amount,

    ROUND(AVG(amount)::numeric, 2) AS average_fraud_amount

FROM transactions
WHERE class = 1
GROUP BY elapsed_hour
ORDER BY fraud_transactions DESC
LIMIT 10;
