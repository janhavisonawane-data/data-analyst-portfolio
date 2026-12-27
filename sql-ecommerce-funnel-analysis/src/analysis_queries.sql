-- 01 Overall funnel
SELECT event_name, COUNT(DISTINCT session_id) AS sessions,
 ROUND(100.0*COUNT(DISTINCT session_id)/(SELECT COUNT(DISTINCT session_id) FROM funnel_events WHERE event_name='view_product'),2) AS pct_of_views
FROM funnel_events GROUP BY event_name
ORDER BY CASE event_name WHEN 'view_product' THEN 1 WHEN 'add_to_cart' THEN 2 WHEN 'begin_checkout' THEN 3 ELSE 4 END;
-- 02 Step-to-step conversion & drop-off (CTE + LAG)
WITH f AS (SELECT event_name, COUNT(DISTINCT session_id) s,
 CASE event_name WHEN 'view_product' THEN 1 WHEN 'add_to_cart' THEN 2 WHEN 'begin_checkout' THEN 3 ELSE 4 END step
 FROM funnel_events GROUP BY event_name)
SELECT event_name, s AS sessions, LAG(s) OVER (ORDER BY step) AS prev_sessions,
 ROUND(100.0*s/LAG(s) OVER (ORDER BY step),2) AS step_conversion_pct,
 LAG(s) OVER (ORDER BY step)-s AS dropped_sessions FROM f ORDER BY step;
-- 03 Conversion by device
SELECT device, COUNT(DISTINCT session_id) sessions,
 COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END) purchases,
 ROUND(100.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT session_id),2) conversion_pct,
 ROUND(SUM(order_value),2) revenue FROM funnel_events GROUP BY device ORDER BY conversion_pct DESC;
-- 04 Conversion by traffic source
SELECT traffic_source, COUNT(DISTINCT session_id) sessions,
 COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END) purchases,
 ROUND(100.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT session_id),2) conversion_pct,
 ROUND(SUM(order_value),2) revenue FROM funnel_events GROUP BY traffic_source ORDER BY conversion_pct DESC;
-- 05 Conversion by category
SELECT product_category, COUNT(DISTINCT session_id) sessions,
 COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END) purchases,
 ROUND(100.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT session_id),2) conversion_pct,
 ROUND(AVG(CASE WHEN event_name='purchase' THEN order_value END),2) avg_order_value
FROM funnel_events GROUP BY product_category ORDER BY conversion_pct DESC;
-- 06 Cart abandonment by device
SELECT device, COUNT(DISTINCT CASE WHEN event_name='add_to_cart' THEN session_id END) carts,
 COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END) purchases,
 ROUND(100.0*(1-1.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT CASE WHEN event_name='add_to_cart' THEN session_id END)),2) cart_abandonment_pct
FROM funnel_events GROUP BY device;
-- 07 Monthly trend
SELECT strftime('%Y-%m',event_time) month, COUNT(DISTINCT session_id) sessions,
 COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END) purchases,
 ROUND(100.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT session_id),2) conversion_pct,
 ROUND(SUM(order_value),2) revenue FROM funnel_events GROUP BY month ORDER BY month;
-- 08 Revenue per session by source (RANK)
SELECT traffic_source, ROUND(SUM(order_value)/COUNT(DISTINCT session_id),2) revenue_per_session,
 RANK() OVER (ORDER BY SUM(order_value)/COUNT(DISTINCT session_id) DESC) rnk
FROM funnel_events GROUP BY traffic_source;
-- 09 Best device x source combos (min 300 sessions)
SELECT device, traffic_source, COUNT(DISTINCT session_id) sessions,
 ROUND(100.0*COUNT(DISTINCT CASE WHEN event_name='purchase' THEN session_id END)/COUNT(DISTINCT session_id),2) conversion_pct
FROM funnel_events GROUP BY device,traffic_source HAVING sessions>=300 ORDER BY conversion_pct DESC;
-- 10 Avg minutes view-to-purchase
WITH v AS (SELECT session_id, MIN(event_time) t0 FROM funnel_events WHERE event_name='view_product' GROUP BY session_id),
p AS (SELECT session_id, MIN(event_time) t1 FROM funnel_events WHERE event_name='purchase' GROUP BY session_id)
SELECT COUNT(*) purchases, ROUND(AVG((julianday(t1)-julianday(t0))*24*60),1) avg_minutes_to_purchase FROM v JOIN p USING(session_id);
