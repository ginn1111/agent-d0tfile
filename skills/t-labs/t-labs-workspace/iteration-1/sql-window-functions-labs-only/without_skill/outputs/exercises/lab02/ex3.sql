-- Lab 2, Exercise 3: rank customers by total complete spend
-- Columns: customer_id, total_spent, spend_rank
-- Order by: spend_rank, customer_id
-- TODO: write your query below, then delete this line
SELECT customer_id, SUM(amount) AS total_spent
FROM orders
WHERE status = 'complete'
GROUP BY customer_id;
