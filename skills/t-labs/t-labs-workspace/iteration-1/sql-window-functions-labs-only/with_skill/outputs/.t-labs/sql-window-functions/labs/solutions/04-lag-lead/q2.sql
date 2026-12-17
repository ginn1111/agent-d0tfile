SELECT rep,
       sale_id,
       sale_date,
       LEAD(sale_date) OVER (PARTITION BY rep ORDER BY sale_date, sale_id) AS next_sale_date
FROM sales
ORDER BY rep, sale_date, sale_id;
