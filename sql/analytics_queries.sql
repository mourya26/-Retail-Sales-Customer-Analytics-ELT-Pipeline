SELECT
    d.year,
    d.month,
    s.region,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_date d ON f.sale_date = d.date_id
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY d.year, d.month, s.region
ORDER BY d.year, d.month, total_revenue DESC;
-- This query retrieves the total revenue per region for each month and year.

SELECT
    p.product_name,
    SUM(f.revenue) AS total_revenue
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_revenue DESC
LIMIT 10;
-- This query retrieves the top 10 products by total revenue.

SELECT
    c.customer_id,
    c.name,
    SUM(f.revenue) AS lifetime_value
FROM fact_sales f
JOIN dim_customer c ON f.customer_id = c.customer_id
GROUP BY c.customer_id, c.name
ORDER BY lifetime_value DESC;
-- This query retrieves the lifetime value of each customer.

SELECT
    s.store_city,
    AVG(f.revenue) AS avg_order_value
FROM fact_sales f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.store_city
ORDER BY avg_order_value DESC;
-- This query retrieves the average order value per store city.

