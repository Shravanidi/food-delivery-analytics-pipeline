-- Demand by hour and day type, for partner shift planning.
CREATE OR REPLACE TABLE mart_hourly_demand AS
SELECT order_hour,
       CASE WHEN weekday IN ('Saturday', 'Sunday') THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT order_date), 1) AS avg_orders_per_day,
       ROUND(AVG(delivery_time_min), 1) AS avg_delivery_min
FROM stg_orders
GROUP BY ALL
ORDER BY day_type, order_hour;
