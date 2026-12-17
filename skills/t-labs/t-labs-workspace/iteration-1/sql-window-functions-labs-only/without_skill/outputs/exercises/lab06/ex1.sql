-- Lab 6, Exercise 1: each complete order with the customer's first and latest complete order amount
-- Columns: customer_id, order_id, amount, first_amount, last_amount
-- Order by: customer_id, order_id
-- TODO: write your query below, then delete this line
SELECT customer_id, order_id, amount
FROM orders
WHERE status = 'complete';
