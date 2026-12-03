SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.city,
    COUNT(f.transaction_id) AS total_transactions,
    ROUND(SUM(f.amount), 2) AS total_transaction_value,
    ROUND(AVG(f.amount), 2) AS average_transaction_value,
    COUNT(*) FILTER (
        WHERE LOWER(f.status) = 'completed'
    ) AS completed_transactions
FROM analytics.fact_transactions f
JOIN analytics.dim_customers c
    ON f.customer_key = c.customer_key
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name,
    c.city
ORDER BY
    total_transaction_value DESC
LIMIT 10;
