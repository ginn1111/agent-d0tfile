-- Lab 4, Exercise 1: days since the customer's previous complete order
-- Columns: customer_id, order_id, order_date, prev_order_date, days_since_prev (integer)
-- Order by: customer_id, order_date
-- TODO: write your query below, then delete this line
SELECT customer_id, order_id, order_date
FROM orders
WHERE status = 'complete';
