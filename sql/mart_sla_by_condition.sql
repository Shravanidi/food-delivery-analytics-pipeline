-- How rain, peak hours and distance affect on-time delivery and ratings.
CREATE OR REPLACE TABLE mart_sla_by_condition AS
SELECT
    CASE WHEN is_raining THEN 'Raining' ELSE 'Dry' END AS weather,
    CASE WHEN order_hour IN (12, 13, 19, 20, 21) THEN 'Peak hour' ELSE 'Off-peak' END AS time_band,
    CASE WHEN distance_km < 3 THEN '0-3 km' WHEN distance_km < 6 THEN '3-6 km' ELSE '6+ km' END AS distance_band,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(delivery_time_min), 1) AS avg_delivery_min,
    ROUND(100.0 * AVG(CASE WHEN is_late THEN 1 ELSE 0 END), 1) AS late_pct,
    ROUND(AVG(rating), 2) AS avg_rating
FROM stg_orders
WHERE status = 'delivered'
GROUP BY ALL
ORDER BY weather, time_band, distance_band;
