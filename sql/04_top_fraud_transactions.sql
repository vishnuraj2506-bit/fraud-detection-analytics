
-- 04. Top 20 Highest-Value Fraudulent Transactions
-- Purpose: Identify the largest fraudulent transactions.

SELECT
    transaction_id,
    transaction_time,
    amount
FROM transactions
WHERE class = 1
ORDER BY amount DESC
LIMIT 20;
