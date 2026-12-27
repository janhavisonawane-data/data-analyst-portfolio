-- Synthetic e-commerce funnel events
CREATE TABLE funnel_events (
  event_id INTEGER PRIMARY KEY,
  session_id TEXT NOT NULL,
  user_id TEXT NOT NULL,
  event_time TIMESTAMP NOT NULL,
  event_name TEXT NOT NULL, -- view_product, add_to_cart, begin_checkout, purchase
  device TEXT, traffic_source TEXT, product_category TEXT,
  order_value REAL DEFAULT 0
);
