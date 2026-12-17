SELECT sale_id,
       region,
       amount,
       ROUND(amount - AVG(amount) OVER (PARTITION BY region), 2) AS diff_from_region_avg
FROM sales
ORDER BY sale_id;
