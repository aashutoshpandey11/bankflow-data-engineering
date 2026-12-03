CREATE SCHEMA IF NOT EXISTS analytics;

-- 1. Customer dimension
CREATE TABLE IF NOT EXISTS analytics.dim_customers (
    customer_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id BIGINT NOT NULL UNIQUE,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    phone TEXT,
    date_of_birth DATE,
    city TEXT,
    country TEXT
);

-- 2. Account dimension
CREATE TABLE IF NOT EXISTS analytics.dim_accounts (
    account_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    account_id BIGINT NOT NULL UNIQUE,
    customer_id BIGINT NOT NULL,
    account_type TEXT,
    account_status TEXT,
    balance NUMERIC(18,2),
    opened_date DATE
);

-- 3. Merchant dimension
CREATE TABLE IF NOT EXISTS analytics.dim_merchants (
    merchant_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    merchant_id BIGINT NOT NULL UNIQUE,
    merchant_name TEXT,
    merchant_category TEXT,
    city TEXT,
    country TEXT
);

-- 4. Date dimension
CREATE TABLE IF NOT EXISTS analytics.dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name TEXT NOT NULL,
    day INTEGER NOT NULL,
    day_of_week INTEGER NOT NULL,
    day_name TEXT NOT NULL,
    is_weekend BOOLEAN NOT NULL
);

-- 5. Transaction fact table
CREATE TABLE IF NOT EXISTS analytics.fact_transactions (
    transaction_id BIGINT PRIMARY KEY,
    customer_key BIGINT NOT NULL,
    account_key BIGINT NOT NULL,
    merchant_key BIGINT NOT NULL,
    date_key INTEGER NOT NULL,
    transaction_timestamp TIMESTAMP NOT NULL,
    transaction_type TEXT,
    amount NUMERIC(18,2) NOT NULL,
    payment_method TEXT,
    status TEXT,

    CONSTRAINT fk_fact_customer
        FOREIGN KEY (customer_key)
        REFERENCES analytics.dim_customers(customer_key),

    CONSTRAINT fk_fact_account
        FOREIGN KEY (account_key)
        REFERENCES analytics.dim_accounts(account_key),

    CONSTRAINT fk_fact_merchant
        FOREIGN KEY (merchant_key)
        REFERENCES analytics.dim_merchants(merchant_key),

    CONSTRAINT fk_fact_date
        FOREIGN KEY (date_key)
        REFERENCES analytics.dim_date(date_key),

    CONSTRAINT chk_fact_amount
        CHECK (amount >= 0)
);

-- Indexes for analytical queries
CREATE INDEX IF NOT EXISTS idx_fact_customer
    ON analytics.fact_transactions(customer_key);

CREATE INDEX IF NOT EXISTS idx_fact_account
    ON analytics.fact_transactions(account_key);

CREATE INDEX IF NOT EXISTS idx_fact_merchant
    ON analytics.fact_transactions(merchant_key);

CREATE INDEX IF NOT EXISTS idx_fact_date
    ON analytics.fact_transactions(date_key);
