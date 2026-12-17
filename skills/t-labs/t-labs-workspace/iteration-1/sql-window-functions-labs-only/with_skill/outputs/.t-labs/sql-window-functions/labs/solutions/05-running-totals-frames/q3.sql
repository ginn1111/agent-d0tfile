SELECT sale_id,
       sale_date,
       amount,
       SUM(amount) OVER (ORDER BY sale_date, sale_id
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM sales
ORDER BY sale_date, sale_id;
