SELECT region,
       sale_id,
       sale_date,
       amount,
       SUM(amount) OVER (PARTITION BY region ORDER BY sale_date, sale_id
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS region_running_total
FROM sales
ORDER BY region, sale_date, sale_id;
