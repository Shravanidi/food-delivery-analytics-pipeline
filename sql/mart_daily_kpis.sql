-- One row per day: the numbers an operations manager checks every morning.
CREATE OR REPLACE TABLE mart_daily_kpis AS
SELECT
    order_date,
    COUNT(*)                                                         AS orders,
    COUNT(*) FILTER (WHERE status = 'delivered')                     AS delivered_orders,
    ROUND(100.0 * AVG(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END), 2) AS cancel_rate_pct,
    ROUND(SUM(net_food_value) FILTER (WHERE status = 'delivered'))   AS gmv_inr,
    ROUND(AVG(net_food_value) FILTER (WHERE status = 'delivered'))   AS avg_order_value_inr,
    ROUND(AVG(delivery_time_min), 1)                                 AS avg_delivery_min,
    ROUND(100.0 * AVG(CASE WHEN is_late THEN 1 ELSE 0 END) FILTER (WHERE status = 'delivered'), 1) AS late_pct,
    ROUND(AVG(rating), 2)                                            AS avg_rating,
    COUNT(DISTINCT customer_id)                                      AS active_customers,
    BOOL_OR(is_raining)                                              AS rain_day
FROM stg_orders
GROUP BY order_date
ORDER BY order_date;
