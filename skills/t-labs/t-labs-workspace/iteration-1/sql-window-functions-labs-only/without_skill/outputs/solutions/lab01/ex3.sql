SELECT o.order_id,
       c.region,
       o.amount,
       ROUND(AVG(o.amount) OVER (PARTITION BY c.region), 2)            AS region_avg,
       ROUND(o.amount - AVG(o.amount) OVER (PARTITION BY c.region), 2) AS diff_from_avg
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
ORDER BY c.region, o.order_id;
