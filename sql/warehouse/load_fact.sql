TRUNCATE TABLE warehouse.fact_sales;

INSERT INTO warehouse.fact_sales
SELECT
    customer_id,
    SUM(amount) AS total_sales,
    COUNT(order_id) AS total_orders
FROM staging.sales_clean
GROUP BY customer_id;