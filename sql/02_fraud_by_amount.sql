
-- 02. Fraud Analysis by Transaction Amount
-- Purpose: Identify fraud patterns across amount categories.

SELECT
    CASE
        WHEN amount < 50 THEN 'Below 50'
        WHEN amount < 100 THEN '50-99'
        WHEN amount < 500 THEN '100-499'
        WHEN amount < 1000 THEN '500-999'
        ELSE '1000 and above'
    END AS amount_category,

    COUNT(*) AS total_transactions,

    SUM(CASE
        WHEN class = 1 THEN 1
        ELSE 0
    END) AS fraud_transactions,

    ROUND(
        100.0 * SUM(CASE
            WHEN class = 1 THEN 1
            ELSE 0
        END) / COUNT(*),
        3
    ) AS fraud_rate_percentage

FROM transactions
GROUP BY amount_category
ORDER BY fraud_rate_percentage DESC;
