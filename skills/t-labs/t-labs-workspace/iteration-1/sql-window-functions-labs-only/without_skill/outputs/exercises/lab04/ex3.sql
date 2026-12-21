-- Lab 4, Exercise 3: complete orders bigger than the customer's previous complete order
-- Columns: customer_id, order_id, prev_amount, amount
-- Order by: customer_id, order_id
-- TODO: write your query below, then delete this line
SELECT customer_id, order_id, amount
FROM orders
WHERE status = 'complete';
