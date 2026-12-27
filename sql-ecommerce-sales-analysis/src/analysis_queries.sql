-- 01_total_kpis
SELECT COUNT(*) delivered_orders, ROUND(SUM(revenue),2) revenue, ROUND(SUM(profit),2) profit, ROUND(AVG(revenue),2) avg_order_value FROM orders WHERE order_status='Delivered';

-- 02_revenue_by_category
SELECT p.category, COUNT(*) orders, ROUND(SUM(o.revenue),2) revenue, ROUND(SUM(o.profit),2) profit FROM orders o JOIN products p USING(product_id) WHERE o.order_status='Delivered' GROUP BY p.category ORDER BY revenue DESC;

-- 03_revenue_by_city
SELECT c.city, c.state, COUNT(*) orders, ROUND(SUM(o.revenue),2) revenue FROM orders o JOIN customers c USING(customer_id) WHERE o.order_status='Delivered' GROUP BY c.city,c.state ORDER BY revenue DESC;

-- 04_monthly_trend
SELECT strftime('%Y-%m',order_date) month, COUNT(*) orders, ROUND(SUM(revenue),2) revenue FROM orders WHERE order_status='Delivered' GROUP BY month ORDER BY month;

-- 05_monthly_growth
WITH m AS (SELECT strftime('%Y-%m',order_date) month, SUM(revenue) revenue FROM orders WHERE order_status='Delivered' GROUP BY month) SELECT month, ROUND(revenue,2) revenue, ROUND(100.0*(revenue-LAG(revenue) OVER (ORDER BY month))/LAG(revenue) OVER (ORDER BY month),2) mom_growth_pct FROM m;

-- 06_top_10_customers
SELECT c.customer_id,c.city,c.segment,COUNT(*) orders,ROUND(SUM(o.revenue),2) lifetime_value FROM orders o JOIN customers c USING(customer_id) WHERE o.order_status='Delivered' GROUP BY c.customer_id ORDER BY lifetime_value DESC LIMIT 10;

-- 07_top_products
SELECT p.product_name,p.category,COUNT(*) orders,SUM(o.quantity) units,ROUND(SUM(o.revenue),2) revenue FROM orders o JOIN products p USING(product_id) WHERE o.order_status='Delivered' GROUP BY p.product_name ORDER BY revenue DESC LIMIT 10;

-- 08_payment_methods
SELECT payment_method,COUNT(*) orders,ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM orders),2) share_pct,ROUND(SUM(revenue),2) revenue FROM orders WHERE order_status='Delivered' GROUP BY payment_method ORDER BY orders DESC;

-- 09_return_rate_by_category
SELECT p.category,COUNT(*) total_orders,SUM(CASE WHEN o.order_status='Returned' THEN 1 ELSE 0 END) returns,ROUND(100.0*SUM(CASE WHEN o.order_status='Returned' THEN 1 ELSE 0 END)/COUNT(*),2) return_rate_pct FROM orders o JOIN products p USING(product_id) GROUP BY p.category ORDER BY return_rate_pct DESC;

-- 10_discount_impact
SELECT CASE WHEN discount_rate=0 THEN 'No discount' WHEN discount_rate<=0.10 THEN 'Up to 10%' ELSE 'Above 10%' END discount_band,COUNT(*) orders,ROUND(AVG(revenue),2) avg_revenue,ROUND(100.0*SUM(profit)/SUM(revenue),2) profit_margin_pct FROM orders WHERE order_status='Delivered' GROUP BY discount_band;

-- 11_segment_performance
SELECT c.segment,COUNT(DISTINCT c.customer_id) customers,COUNT(*) orders,ROUND(SUM(o.revenue),2) revenue,ROUND(AVG(o.revenue),2) avg_order_value FROM orders o JOIN customers c USING(customer_id) WHERE o.order_status='Delivered' GROUP BY c.segment ORDER BY revenue DESC;

-- 12_repeat_customers
WITH x AS (SELECT customer_id,COUNT(*) orders FROM orders WHERE order_status='Delivered' GROUP BY customer_id) SELECT CASE WHEN orders=1 THEN 'One-time' WHEN orders<=3 THEN '2-3 orders' ELSE '4+ orders' END customer_type,COUNT(*) customers FROM x GROUP BY customer_type;

-- 13_best_product_per_category
WITH x AS (SELECT p.category,p.product_name,SUM(o.revenue) revenue,RANK() OVER (PARTITION BY p.category ORDER BY SUM(o.revenue) DESC) rnk FROM orders o JOIN products p USING(product_id) WHERE o.order_status='Delivered' GROUP BY p.category,p.product_name) SELECT category,product_name,ROUND(revenue,2) revenue FROM x WHERE rnk=1;

-- 14_weekend_vs_weekday
SELECT CASE WHEN strftime('%w',order_date) IN ('0','6') THEN 'Weekend' ELSE 'Weekday' END day_type,COUNT(*) orders,ROUND(SUM(revenue),2) revenue,ROUND(AVG(revenue),2) avg_order_value FROM orders WHERE order_status='Delivered' GROUP BY day_type;

-- 15_running_revenue
WITH m AS (SELECT strftime('%Y-%m',order_date) month,SUM(revenue) revenue FROM orders WHERE order_status='Delivered' GROUP BY month) SELECT month,ROUND(revenue,2) monthly_revenue,ROUND(SUM(revenue) OVER (ORDER BY month),2) running_revenue FROM m;
