-- Lab 1, Exercise 1: grand total next to each complete order
-- Columns: order_id, customer_id, amount, grand_total
-- Order by: order_id
-- TODO: write your query below, then delete this line
SELECT order_id, customer_id, amount
FROM orders
WHERE status = 'complete'
ORDER BY order_id;
