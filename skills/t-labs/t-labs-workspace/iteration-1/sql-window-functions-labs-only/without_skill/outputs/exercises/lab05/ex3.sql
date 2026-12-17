-- Lab 5, Exercise 3: 3-order moving average of complete orders
-- Columns: order_id, order_date, amount, moving_avg_3 (2 decimals)
-- Order by: order_date, order_id
-- TODO: write your query below, then delete this line
SELECT order_id, order_date, amount
FROM orders
WHERE status = 'complete';
