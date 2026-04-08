CREATE SCHEMA staging;
CREATE SCHEMA warehouse;
CREATE SCHEMA audit;

-- Staging table
CREATE TABLE staging.sales_raw (
    order_id INT,
    customer_id INT,
    amount NUMERIC,
    order_date DATE
);

-- Dimension table
CREATE TABLE warehouse.dim_customer (
    customer_id INT PRIMARY KEY,
    customer_name TEXT,
    region TEXT
);

-- Fact table
CREATE TABLE warehouse.fact_sales (
    customer_id INT,
    total_sales NUMERIC,
    total_orders INT
);

-- Audit table
CREATE TABLE audit.etl_audit (
    job_name TEXT,
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    status TEXT,
    row_count INT
);