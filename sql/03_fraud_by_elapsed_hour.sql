
-- 03. Fraud Analysis by Elapsed Hour
-- Purpose: Identify hours with higher fraud rates.

SELECT
    FLOOR(transaction_time / 3600) AS elapsed_hour,

    COUNT(*) AS total_transactions,

    SUM(
        CASE
            WHEN class = 1 THEN 1
            ELSE 0
        END
    ) AS fraud_transactions,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN class = 1 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        3
    ) AS fraud_rate_percentage

FROM transactions
GROUP BY elapsed_hour
ORDER BY fraud_rate_percentage DESC;
