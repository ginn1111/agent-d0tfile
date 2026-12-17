SELECT day,
       revenue,
       LEAD(revenue) OVER (ORDER BY day)           AS prev_revenue,
       revenue - LEAD(revenue) OVER (ORDER BY day) AS change
FROM daily_revenue
ORDER BY day;
