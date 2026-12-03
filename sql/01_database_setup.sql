-- Remove the empty customer table
DROP TABLE customers;

-- Recreate customers in exact CSV column order
CREATE TABLE customers (
    customer_id BIGINT PRIMARY KEY,
    age INTEGER,
    gender VARCHAR(20),
    location VARCHAR(100),
    income_bracket VARCHAR(30),
    occupation VARCHAR(100),
    education_level VARCHAR(50),
    marital_status VARCHAR(30),
    household_size INTEGER,
    acquisition_channel VARCHAR(50),
    customer_segment VARCHAR(30),
    savings_account BOOLEAN,
    credit_card BOOLEAN,
    personal_loan BOOLEAN,
    investment_account BOOLEAN,
    insurance_product BOOLEAN,
    active_products INTEGER,
    app_logins_frequency INTEGER,
    feature_usage_diversity INTEGER,
    bill_payment_user BOOLEAN,
    auto_savings_enabled BOOLEAN,
    credit_utilization_ratio DOUBLE PRECISION,
    international_transactions INTEGER,
    failed_transactions INTEGER,
    tx_count INTEGER,
    avg_tx_value DOUBLE PRECISION,
    total_tx_volume BIGINT,
    first_tx DATE,
    last_tx DATE,
    base_satisfaction DOUBLE PRECISION,
    tx_satisfaction DOUBLE PRECISION,
    product_satisfaction DOUBLE PRECISION,
    satisfaction_score INTEGER,
    nps_score INTEGER,
    last_survey_date DATE,
    support_tickets_count INTEGER,
    resolved_tickets_ratio DOUBLE PRECISION,
    app_store_rating DOUBLE PRECISION,
    feedback_sentiment TEXT,
    feature_requests TEXT,
    complaint_topics TEXT,
    clv_segment VARCHAR(30),
    monthly_transaction_count DOUBLE PRECISION,
    average_transaction_value DOUBLE PRECISION,
    total_transaction_volume BIGINT,
    transaction_frequency DOUBLE PRECISION,
    last_transaction_date DATE,
    preferred_transaction_type VARCHAR(50),
    first_transaction_date DATE,
    weekend_transaction_ratio DOUBLE PRECISION,
    avg_daily_transactions DOUBLE PRECISION,
    customer_tenure DOUBLE PRECISION,
    churn_probability DOUBLE PRECISION,
    customer_lifetime_value DOUBLE PRECISION
);

CREATE TABLE IF NOT EXISTS transactions (
    customer_id BIGINT,
    date DATE,
    amount BIGINT,
    type VARCHAR(30)
);

CREATE INDEX IF NOT EXISTS idx_transaction_customer
ON transactions(customer_id);

CREATE INDEX IF NOT EXISTS idx_transaction_date
ON transactions(date);