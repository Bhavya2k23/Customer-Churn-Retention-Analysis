-- ==========================================
-- 1. CUSTOMER INACTIVITY ANALYSIS
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_transaction_volume

    FROM transactions
    GROUP BY customer_id
)

SELECT
    customer_id,
    last_transaction_date,
    total_transactions,
    total_transaction_volume,

    DATE '2023-12-29' - last_transaction_date
        AS days_inactive,

    CASE
        WHEN DATE '2023-12-29' - last_transaction_date >= 90
            THEN '90+ Days Inactive'

        WHEN DATE '2023-12-29' - last_transaction_date >= 60
            THEN '60-89 Days Inactive'

        WHEN DATE '2023-12-29' - last_transaction_date >= 30
            THEN '30-59 Days Inactive'

        ELSE 'Recently Active'
    END AS inactivity_status

FROM customer_activity

ORDER BY days_inactive DESC;


-- ==========================================
-- 2. CUSTOMER INACTIVITY SUMMARY
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date

    FROM transactions
    GROUP BY customer_id
),

inactivity_analysis AS (

    SELECT
        customer_id,

        DATE '2023-12-29' - last_transaction_date
            AS days_inactive

    FROM customer_activity
),

inactivity_summary AS (

    SELECT
        CASE
            WHEN days_inactive >= 90 THEN '90+ Days Inactive'
            WHEN days_inactive >= 60 THEN '60-89 Days Inactive'
            WHEN days_inactive >= 30 THEN '30-59 Days Inactive'
            ELSE 'Recently Active'
        END AS inactivity_status,

        CASE
            WHEN days_inactive >= 90 THEN 1
            WHEN days_inactive >= 60 THEN 2
            WHEN days_inactive >= 30 THEN 3
            ELSE 4
        END AS sort_order

    FROM inactivity_analysis
)

SELECT
    inactivity_status,

    COUNT(*) AS total_customers,

    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS customer_percentage

FROM inactivity_summary

GROUP BY inactivity_status, sort_order

ORDER BY sort_order;

-- ==========================================
-- 3. HIGH-VALUE INACTIVE CUSTOMER ANALYSIS
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_transaction_volume

    FROM transactions
    GROUP BY customer_id
),

customer_inactivity AS (

    SELECT
        customer_id,
        last_transaction_date,
        total_transactions,
        total_transaction_volume,

        DATE '2023-12-29' - last_transaction_date
            AS days_inactive

    FROM customer_activity
)

SELECT
    c.customer_id,
    c.customer_segment,
    c.clv_segment,
    c.customer_lifetime_value,

    a.last_transaction_date,
    a.days_inactive,
    a.total_transactions,
    a.total_transaction_volume

FROM customers c

INNER JOIN customer_inactivity a
    ON c.customer_id = a.customer_id

WHERE a.days_inactive >= 30

ORDER BY
    c.customer_lifetime_value DESC

LIMIT 100;


-- ==========================================
-- 4. CUSTOMER SEGMENT-WISE INACTIVITY
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date

    FROM transactions
    GROUP BY customer_id
),

customer_inactivity AS (

    SELECT
        customer_id,

        DATE '2023-12-29' - last_transaction_date
            AS days_inactive

    FROM customer_activity
)

SELECT
    c.customer_segment,

    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE a.days_inactive >= 30
    ) AS inactive_customers,

    ROUND(
        COUNT(*) FILTER (
            WHERE a.days_inactive >= 30
        ) * 100.0 / COUNT(*),
        2
    ) AS inactivity_percentage

FROM customers c

INNER JOIN customer_inactivity a
    ON c.customer_id = a.customer_id

GROUP BY c.customer_segment

ORDER BY inactivity_percentage DESC;

-- ==========================================
-- 5. HIGH-VALUE INACTIVE CUSTOMERS
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_transaction_volume

    FROM transactions
    GROUP BY customer_id
)

SELECT
    c.customer_id,
    c.customer_segment,
    c.clv_segment,
    c.customer_lifetime_value,

    a.last_transaction_date,

    DATE '2023-12-29' - a.last_transaction_date
        AS days_inactive,

    a.total_transactions,
    a.total_transaction_volume

FROM customers c

INNER JOIN customer_activity a
    ON c.customer_id = a.customer_id

WHERE
    DATE '2023-12-29' - a.last_transaction_date >= 30
    AND c.clv_segment IN ('Platinum', 'Gold')

ORDER BY
    c.customer_lifetime_value DESC

LIMIT 100;

-- ==========================================
-- 6. INACTIVITY BY CLV SEGMENT
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date

    FROM transactions
    GROUP BY customer_id
),

inactivity_analysis AS (

    SELECT
        c.customer_id,
        c.clv_segment,
        DATE '2023-12-29' - a.last_transaction_date
            AS days_inactive

    FROM customers c

    INNER JOIN customer_activity a
        ON c.customer_id = a.customer_id
)

SELECT
    clv_segment,

    COUNT(*) AS total_customers,

    COUNT(*) FILTER (
        WHERE days_inactive >= 30
    ) AS inactive_customers,

    ROUND(
        COUNT(*) FILTER (
            WHERE days_inactive >= 30
        ) * 100.0 / COUNT(*),
        2
    ) AS inactivity_percentage

FROM inactivity_analysis

GROUP BY clv_segment

ORDER BY inactivity_percentage DESC;

-- ==========================================
-- 7. CUSTOMER ENGAGEMENT VS INACTIVITY
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date

    FROM transactions
    GROUP BY customer_id
),

customer_engagement AS (

    SELECT
        c.customer_id,

        CASE
            WHEN DATE '2023-12-29' - a.last_transaction_date >= 30
                THEN 'Inactive'
            ELSE 'Active'
        END AS activity_status,

        c.app_logins_frequency,
        c.feature_usage_diversity,
        c.active_products,
        c.satisfaction_score,
        c.support_tickets_count

    FROM customers c

    INNER JOIN customer_activity a
        ON c.customer_id = a.customer_id
)

SELECT
    activity_status,

    COUNT(*) AS total_customers,

    ROUND(AVG(app_logins_frequency), 2)
        AS avg_app_logins,

    ROUND(AVG(feature_usage_diversity), 2)
        AS avg_feature_usage,

    ROUND(AVG(active_products), 2)
        AS avg_active_products,

    ROUND(AVG(satisfaction_score), 2)
        AS avg_satisfaction,

    ROUND(AVG(support_tickets_count), 2)
        AS avg_support_tickets

FROM customer_engagement

GROUP BY activity_status
ORDER BY activity_status;

-- ==========================================
-- 8. HIGH-VALUE INACTIVE CUSTOMER SUMMARY
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date

    FROM transactions
    GROUP BY customer_id
),

customer_status AS (

    SELECT
        c.customer_id,
        c.clv_segment,
        c.customer_lifetime_value,

        DATE '2023-12-29' - a.last_transaction_date
            AS days_inactive

    FROM customers c

    INNER JOIN customer_activity a
        ON c.customer_id = a.customer_id
)

SELECT
    clv_segment,
    COUNT(*) AS total_inactive_customers,

    ROUND(
        AVG(customer_lifetime_value)::NUMERIC,
        2
    ) AS average_lifetime_value,

    ROUND(
        SUM(customer_lifetime_value)::NUMERIC,
        2
    ) AS total_lifetime_value

FROM customer_status

WHERE days_inactive >= 30
  AND clv_segment IN ('Gold', 'Platinum')

GROUP BY clv_segment

ORDER BY total_lifetime_value DESC;

-- ==========================================
-- 9. CUSTOMER RETENTION PRIORITY
-- ==========================================

WITH customer_activity AS (

    SELECT
        customer_id,
        MAX(date) AS last_transaction_date,
        COUNT(*) AS total_transactions,
        SUM(amount) AS total_transaction_volume

    FROM transactions
    GROUP BY customer_id
),

customer_retention AS (

    SELECT
        c.customer_id,
        c.customer_segment,
        c.clv_segment,
        c.customer_lifetime_value,

        a.last_transaction_date,
        a.total_transactions,
        a.total_transaction_volume,

        DATE '2023-12-29' - a.last_transaction_date
            AS days_inactive

    FROM customers c

    INNER JOIN customer_activity a
        ON c.customer_id = a.customer_id

    WHERE DATE '2023-12-29' - a.last_transaction_date >= 30
)

SELECT
    customer_id,
    customer_segment,
    clv_segment,
    customer_lifetime_value,
    days_inactive,
    total_transactions,
    total_transaction_volume,

    CASE
        WHEN clv_segment = 'Platinum'
            THEN 'High Priority'

        WHEN clv_segment = 'Gold'
             AND days_inactive >= 60
            THEN 'High Priority'

        WHEN clv_segment = 'Gold'
            THEN 'Medium Priority'

        ELSE 'Low Priority'
    END AS retention_priority

FROM customer_retention

ORDER BY
    CASE
        WHEN clv_segment = 'Platinum' THEN 1
        WHEN clv_segment = 'Gold' THEN 2
        ELSE 3
    END,
    days_inactive DESC,
    customer_lifetime_value DESC

LIMIT 100;