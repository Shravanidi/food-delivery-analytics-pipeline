-- City x month trend with month-on-month growth (window function).
CREATE OR REPLACE TABLE mart_city_month AS
WITH m AS (
    SELECT city, date_trunc('month', order_date) AS month,
           COUNT(*) AS orders,
           ROUND(SUM(net_food_value) FILTER (WHERE status = 'delivered')) AS gmv_inr,
           ROUND(100.0 * AVG(CASE WHEN is_late THEN 1 ELSE 0 END) FILTER (WHERE status = 'delivered'), 1) AS late_pct
    FROM stg_orders
    GROUP BY city, month
)
SELECT city, CAST(month AS DATE) AS month, orders, gmv_inr, late_pct,
       ROUND(100.0 * (orders - LAG(orders) OVER w) / LAG(orders) OVER w, 1) AS orders_mom_pct
FROM m
WINDOW w AS (PARTITION BY city ORDER BY month)
ORDER BY city, month;
