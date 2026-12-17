-- Lab 2, Exercise 2: rank complete orders by amount within each region
-- Columns: region, order_id, amount, rnk, dense_rnk
-- Order by: region, rnk, order_id
-- TODO: write your query below, then delete this line
SELECT c.region, o.order_id, o.amount
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete';
