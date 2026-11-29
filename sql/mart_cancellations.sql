-- Why orders are cancelled, by kitchen speed and payment method.
CREATE OR REPLACE TABLE mart_cancellations AS
SELECT kitchen_speed, payment_method, cancel_reason,
       COUNT(*) AS cancelled_orders,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_all_cancellations
FROM stg_orders
WHERE status = 'cancelled'
GROUP BY ALL
ORDER BY cancelled_orders DESC;
