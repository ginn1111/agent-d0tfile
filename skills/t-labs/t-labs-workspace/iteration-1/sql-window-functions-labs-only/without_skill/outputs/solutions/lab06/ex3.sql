WITH region_month AS (
    SELECT c.region,
           strftime('%Y-%m', o.order_date) AS month,
           SUM(o.amount) AS revenue
    FROM orders AS o
    JOIN customers AS c ON c.customer_id = o.customer_id
    WHERE o.status = 'complete'
    GROUP BY c.region, month
)
SELECT region,
       month,
       revenue,
       SUM(revenue) OVER (PARTITION BY region ORDER BY month)         AS running_revenue,
       RANK()       OVER (PARTITION BY region ORDER BY revenue DESC)  AS best_month_rank,
       ROUND(100.0 * revenue / SUM(revenue) OVER (PARTITION BY month), 1) AS share_of_month
FROM region_month
ORDER BY region, month;
