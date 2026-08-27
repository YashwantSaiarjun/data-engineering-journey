INSERT INTO orders
(order_id, customer_id, product, quantity, price, order_date, revenue)
SELECT
    order_id,
    customer_id,
    product,
    quantity,
    price,
    order_date,
    quantity * price AS revenue
FROM staging_orders
ON CONFLICT (order_id)
DO UPDATE SET
    customer_id = EXCLUDED.customer_id,
    product = EXCLUDED.product,
    quantity = EXCLUDED.quantity,
    price = EXCLUDED.price,
    order_date = EXCLUDED.order_date,
    revenue = EXCLUDED.revenue;