-- Rule 1: Every order must belong to an existing customer.
SELECT o.*
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;

-- Rule 2: No two customers should share an email address.
SELECT email, COUNT(*)
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item must have a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity IS NULL OR quantity < 1;

-- Rule 4: No product should have negative stock.
SELECT *
FROM products
WHERE stock < 0;

-- Rule 4 Verification: Confirm the query can return matching products.
SELECT *
FROM products
WHERE stock < 200;

-- Rule 5: Every order must have at least one item.
SELECT o.id
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
WHERE oi.order_id IS NULL;

-- Stretch: Compare recorded order totals with calculated totals.
SELECT
    o.id,
    o.total AS recorded_total,
    SUM(oi.quantity * oi.unit_price) AS calculated_total
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id, o.total
HAVING ABS(o.total - SUM(oi.quantity * oi.unit_price)) > 0.01;
