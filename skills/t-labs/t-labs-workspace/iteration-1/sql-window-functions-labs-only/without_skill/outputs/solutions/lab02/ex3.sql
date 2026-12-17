SELECT customer_id,
       SUM(amount) AS total_spent,
       RANK() OVER (ORDER BY SUM(amount) DESC) AS spend_rank
FROM orders
WHERE status = 'complete'
GROUP BY customer_id
ORDER BY spend_rank, customer_id;
