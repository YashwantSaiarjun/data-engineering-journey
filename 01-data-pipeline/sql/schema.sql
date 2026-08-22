CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id VARCHAR(20),
    product VARCHAR(100),
    quantity INTEGER,
    price NUMERIC(10,2),
    order_date DATE,
    revenue NUMERIC(12,2)
);