SELECT o.customer_id,
       c.name,
       SUM(o.amount) AS total_spent,
       NTILE(4) OVER (ORDER BY SUM(o.amount) DESC) AS quartile
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
GROUP BY o.customer_id, c.name
ORDER BY quartile, total_spent DESC;
