
-- 08. Create Fraud Business Summary View
-- Purpose: Create a reusable summary for business reporting.

CREATE OR REPLACE VIEW fraud_business_summary AS

SELECT
    class,

    COUNT(*) AS transaction_count,

    ROUND(AVG(amount)::numeric, 2) AS average_amount,

    ROUND(SUM(amount)::numeric, 2) AS total_amount,

    ROUND(MIN(amount)::numeric, 2) AS minimum_amount,

    ROUND(MAX(amount)::numeric, 2) AS maximum_amount,

    ROUND(
        100.0 * COUNT(*) /
        (SELECT COUNT(*) FROM transactions),
        4
    ) AS percentage_of_all_transactions

FROM transactions
GROUP BY class;
