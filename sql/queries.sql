-- Retail Sales Analysis - key SQL queries
-- Run against data/retail.db after `python -m src.data_loader`

-- 1. Monthly revenue trend
SELECT strftime('%Y-%m', t.order_date) AS month,
       ROUND(SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)), 2) AS net_revenue,
       COUNT(DISTINCT t.order_id) AS orders
FROM transactions t
JOIN products p ON p.product_id = t.product_id
GROUP BY month
ORDER BY month;

-- 2. Top 10 products by revenue
SELECT p.product_id, p.product_name, p.category,
       ROUND(SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)), 2) AS revenue,
       SUM(t.quantity) AS units_sold
FROM transactions t
JOIN products p ON p.product_id = t.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY revenue DESC
LIMIT 10;

-- 3. Region performance with profit
SELECT t.region,
       ROUND(SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)), 2) AS revenue,
       ROUND(SUM(t.quantity * (p.unit_price * (1 - t.discount_pct/100.0) - p.unit_cost)), 2) AS profit,
       COUNT(DISTINCT t.order_id) AS orders
FROM transactions t
JOIN products p ON p.product_id = t.product_id
GROUP BY t.region
ORDER BY revenue DESC;

-- 4. Top 20 customers by lifetime value
SELECT c.customer_id, c.customer_name, c.city,
       ROUND(SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)), 2) AS ltv,
       COUNT(DISTINCT t.order_id) AS orders
FROM transactions t
JOIN products p ON p.product_id = t.product_id
JOIN customers c ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY ltv DESC
LIMIT 20;

-- 5. Category share of revenue
SELECT p.category,
       ROUND(SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)), 2) AS revenue,
       ROUND(100.0 * SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0))
             / (SELECT SUM(t2.quantity * p2.unit_price * (1 - t2.discount_pct/100.0))
                FROM transactions t2 JOIN products p2 ON p2.product_id = t2.product_id), 2) AS pct_of_total
FROM transactions t
JOIN products p ON p.product_id = t.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- 6. Year-over-year growth
WITH yearly AS (
  SELECT strftime('%Y', t.order_date) AS yr,
         SUM(t.quantity * p.unit_price * (1 - t.discount_pct/100.0)) AS revenue
  FROM transactions t
  JOIN products p ON p.product_id = t.product_id
  GROUP BY yr
)
SELECT yr, ROUND(revenue, 2) AS revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY yr)) / LAG(revenue) OVER (ORDER BY yr), 2) AS yoy_pct
FROM yearly;
