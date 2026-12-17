SELECT sale_id,
       amount,
       SUM(amount) OVER () AS grand_total
FROM sales
ORDER BY sale_id;
