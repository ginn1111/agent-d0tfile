-- Lab 6, Exercise 3 (capstone): regional monthly report (complete orders)
-- Columns: region, month, revenue, running_revenue, best_month_rank, share_of_month (1 decimal)
-- Order by: region, month
-- TODO: write your query below, then delete this line
SELECT c.region, strftime('%Y-%m', o.order_date) AS month, SUM(o.amount) AS revenue
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
GROUP BY c.region, month;
