SELECT day,
       revenue,
       ROUND(AVG(revenue) OVER (ORDER BY day
                                ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM daily_revenue
ORDER BY day;
