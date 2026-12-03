SELECT
    status,
    COUNT(transaction_id) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value,
    ROUND(
        COUNT(transaction_id) * 100.0 /
        SUM(COUNT(transaction_id)) OVER (),
        2
    ) AS transaction_percentage
FROM analytics.fact_transactions
GROUP BY status
ORDER BY total_transactions DESC;
