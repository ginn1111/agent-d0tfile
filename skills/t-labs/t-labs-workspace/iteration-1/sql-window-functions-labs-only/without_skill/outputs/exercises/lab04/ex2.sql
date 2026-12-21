-- Lab 4, Exercise 2: month-over-month revenue (complete orders)
-- Columns: month, revenue, prev_revenue, change, pct_change (1 decimal)
-- Order by: month
-- TODO: write your query below, then delete this line
SELECT strftime('%Y-%m', order_date) AS month, SUM(amount) AS revenue
FROM orders
WHERE status = 'complete'
GROUP BY month;
