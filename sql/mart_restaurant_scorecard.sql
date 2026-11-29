-- Restaurant scorecard for the last 90 days, ranked within each city.
CREATE OR REPLACE TABLE mart_restaurant_scorecard AS
WITH recent AS (
    SELECT * FROM stg_orders
    WHERE order_date > (SELECT MAX(order_date) FROM stg_orders) - INTERVAL 90 DAY
), s AS (
    SELECT city, restaurant_id, restaurant_name, cuisine, kitchen_speed,
           COUNT(*) AS orders,
           ROUND(SUM(net_food_value) FILTER (WHERE status = 'delivered')) AS gmv_inr,
           ROUND(AVG(prep_time_min), 1) AS avg_prep_min,
           ROUND(100.0 * AVG(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END), 1) AS cancel_rate_pct,
           ROUND(AVG(rating), 2) AS avg_rating
    FROM recent
    GROUP BY ALL
)
SELECT *,
       RANK() OVER (PARTITION BY city ORDER BY gmv_inr DESC) AS gmv_rank_in_city,
       CASE WHEN cancel_rate_pct >= 7 OR avg_rating < 3.8 THEN 'Needs review'
            WHEN avg_rating >= 4.3 AND cancel_rate_pct < 4 THEN 'Star'
            ELSE 'OK' END AS health
FROM s
ORDER BY city, gmv_rank_in_city;
