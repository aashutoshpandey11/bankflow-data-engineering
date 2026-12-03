SELECT
    d.year,
    d.month,
    d.month_name,
    COUNT(f.transaction_id) AS total_transactions,
    ROUND(SUM(f.amount), 2) AS total_transaction_value,
    ROUND(AVG(f.amount), 2) AS average_transaction_value,
    COUNT(*) FILTER (WHERE LOWER(f.status) = 'completed') AS completed_transactions,
    COUNT(*) FILTER (WHERE LOWER(f.status) = 'pending') AS pending_transactions,
    COUNT(*) FILTER (WHERE LOWER(f.status) = 'failed') AS failed_transactions
FROM analytics.fact_transactions f
JOIN analytics.dim_date d
    ON f.date_key = d.date_key
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;
