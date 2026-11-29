-- Staging model: typed, cleaned orders joined to restaurant attributes.
-- One row per valid order.
CREATE OR REPLACE TABLE stg_orders AS
SELECT
    o.order_id,
    CAST(o.order_ts AS TIMESTAMP)                       AS order_ts,
    CAST(o.order_ts AS DATE)                            AS order_date,
    EXTRACT(hour FROM CAST(o.order_ts AS TIMESTAMP))    AS order_hour,
    dayname(CAST(o.order_ts AS DATE))                   AS weekday,
    o.city,
    o.zone,
    o.restaurant_id,
    r.restaurant_name,
    r.cuisine,
    r.kitchen_speed,
    o.customer_id,
    o.partner_id,
    CAST(o.items AS INTEGER)                            AS items,
    CAST(o.order_value AS DOUBLE)                       AS order_value,
    CAST(o.discount AS DOUBLE)                          AS discount,
    CAST(o.delivery_fee AS DOUBLE)                      AS delivery_fee,
    CAST(o.order_value AS DOUBLE) - CAST(o.discount AS DOUBLE) AS net_food_value,
    o.payment_method,
    CAST(o.distance_km AS DOUBLE)                       AS distance_km,
    CAST(o.prep_time_min AS INTEGER)                    AS prep_time_min,
    TRY_CAST(o.delivery_time_min AS INTEGER)            AS delivery_time_min,
    CAST(o.is_raining AS INTEGER) = 1                   AS is_raining,
    o.status,
    o.cancel_reason,
    TRY_CAST(o.rating AS INTEGER)                       AS rating,
    TRY_CAST(o.delivery_time_min AS INTEGER) > 40       AS is_late
FROM raw_orders o
LEFT JOIN restaurants r USING (restaurant_id);
