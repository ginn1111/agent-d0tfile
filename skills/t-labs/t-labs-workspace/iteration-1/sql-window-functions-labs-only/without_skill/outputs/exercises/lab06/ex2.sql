-- Lab 6, Exercise 2: customers split into spend quartiles (complete orders)
-- Columns: customer_id, name, total_spent, quartile
-- Order by: quartile, total_spent DESC
-- TODO: write your query below, then delete this line
SELECT o.customer_id, c.name, SUM(o.amount) AS total_spent
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
GROUP BY o.customer_id, c.name;
