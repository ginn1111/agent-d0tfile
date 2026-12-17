-- Lab 5, Exercise 1: each customer's running complete spend
-- Columns: customer_id, order_id, order_date, amount, running_total
-- Order by: customer_id, order_date
-- TODO: write your query below, then delete this line
SELECT customer_id, order_id, order_date, amount
FROM orders
WHERE status = 'complete';
