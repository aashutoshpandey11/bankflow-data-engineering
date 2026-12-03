SELECT
    m.merchant_category,
    COUNT(f.transaction_id) AS total_transactions,
    ROUND(SUM(f.amount), 2) AS total_transaction_value,
    ROUND(AVG(f.amount), 2) AS average_transaction_value,
    COUNT(*) FILTER (
        WHERE LOWER(f.status) = 'completed'
    ) AS completed_transactions,
    COUNT(*) FILTER (
        WHERE LOWER(f.status) = 'failed'
    ) AS failed_transactions
FROM analytics.fact_transactions f
JOIN analytics.dim_merchants m
    ON f.merchant_key = m.merchant_key
GROUP BY
    m.merchant_category
ORDER BY
    total_transaction_value DESC;
