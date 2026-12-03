SELECT COUNT(*) AS total_transactions
FROM transactions;

SELECT
    COUNT(DISTINCT customer_id) AS unique_customers
FROM transactions;

SELECT
    MIN(date) AS first_transaction,
    MAX(date) AS last_transaction
FROM transactions;

SELECT
    type,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;

SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(amount) AS total_transaction_volume,
    ROUND(AVG(amount), 2) AS average_transaction_value,
    MIN(date) AS first_transaction_date,
    MAX(date) AS last_transaction_date
FROM transactions;

SELECT
    type,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;

SELECT
    TO_CHAR(date, 'YYYY-MM') AS transaction_month,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount
FROM transactions
GROUP BY TO_CHAR(date, 'YYYY-MM')
ORDER BY transaction_month;

SELECT
    customer_id,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_transaction_volume,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY customer_id
ORDER BY total_transaction_volume DESC
LIMIT 10;

SELECT
    customer_id,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_transaction_volume,
    MIN(date) AS first_transaction,
    MAX(date) AS last_transaction
FROM transactions
GROUP BY customer_id
ORDER BY total_transaction_volume DESC;

-- ==========================================
-- 8. MONTHLY ACTIVE CUSTOMER ANALYSIS
-- ==========================================

SELECT
    TO_CHAR(date, 'YYYY-MM') AS transaction_month,
    COUNT(DISTINCT customer_id) AS active_customers,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_transaction_volume,
    ROUND(AVG(amount), 2) AS average_transaction_value

FROM transactions

GROUP BY TO_CHAR(date, 'YYYY-MM')

ORDER BY transaction_month;