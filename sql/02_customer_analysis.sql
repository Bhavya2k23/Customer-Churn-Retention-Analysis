SELECT COUNT(*) AS total_customers
FROM customers;

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM customers;

SELECT
    COUNT(*) FILTER (
        WHERE credit_utilization_ratio IS NULL
    ) AS missing_credit_utilization,

    COUNT(*) FILTER (
        WHERE feature_requests IS NULL
    ) AS missing_feature_requests,

    COUNT(*) FILTER (
        WHERE complaint_topics IS NULL
    ) AS missing_complaint_topics

FROM customers;

