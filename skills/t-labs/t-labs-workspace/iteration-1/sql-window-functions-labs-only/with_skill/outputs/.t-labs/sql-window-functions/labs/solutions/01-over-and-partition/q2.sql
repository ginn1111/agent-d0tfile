SELECT sale_id,
       region,
       amount,
       SUM(amount) OVER (PARTITION BY region)   AS region_total,
       COUNT(*)    OVER (PARTITION BY region)   AS region_sales
FROM sales
ORDER BY sale_id;
