USE sales_reporting;

-- Daily Revenue
SELECT date, SUM(revenue) AS total_revenue, SUM(profit) AS total_profit
FROM sales_cleaned
GROUP BY date
ORDER BY date DESC;

-- Revenue by Product
SELECT product_id, product_name, category,
       SUM(quantity) AS qty_sold,
       SUM(revenue) AS revenue
FROM sales_cleaned
GROUP BY product_id, product_name, category
ORDER BY revenue DESC;

-- Revenue by Region
SELECT region,
       SUM(revenue) AS revenue,
       SUM(profit) AS profit
FROM sales_cleaned
GROUP BY region
ORDER BY revenue DESC;

