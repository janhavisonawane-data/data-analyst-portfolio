CREATE TABLE customers (
  customer_id INTEGER PRIMARY KEY, customer_name TEXT, city TEXT, state TEXT,
  gender TEXT, age INTEGER, segment TEXT, signup_date DATE);
CREATE TABLE products (
  product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT,
  unit_price REAL, margin_rate REAL);
CREATE TABLE orders (
  order_id INTEGER PRIMARY KEY, order_date DATE,
  customer_id INTEGER REFERENCES customers(customer_id),
  product_id INTEGER REFERENCES products(product_id),
  quantity INTEGER, unit_price REAL, discount_rate REAL,
  revenue REAL, cost REAL, profit REAL,
  payment_method TEXT, order_status TEXT);
