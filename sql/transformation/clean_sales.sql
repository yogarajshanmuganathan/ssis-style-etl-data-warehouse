DROP TABLE IF EXISTS staging.sales_clean;

CREATE TABLE staging.sales_clean AS
SELECT
    order_id,
    customer_id,
    CASE WHEN amount < 0 THEN 0 ELSE amount END AS amount,
    order_date
FROM staging.sales_raw;