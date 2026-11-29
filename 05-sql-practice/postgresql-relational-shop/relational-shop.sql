-- Run once in an empty PostgreSQL database.
BEGIN;

CREATE TABLE customer (
    id serial PRIMARY KEY,
    name varchar(255),
    phone varchar(30),
    email varchar(255)
);

CREATE TABLE product (
    id serial PRIMARY KEY,
    name varchar(255),
    description text,
    price integer
);

CREATE TABLE product_photo (
    id serial PRIMARY KEY,
    url varchar(255),
    product_id integer REFERENCES product(id)
);

CREATE TABLE cart (
    id serial PRIMARY KEY,
    customer_id integer REFERENCES customer(id)
);

CREATE TABLE cart_product (
    cart_id integer REFERENCES cart(id),
    product_id integer REFERENCES product(id)
);

INSERT INTO customer (name, phone, email)
VALUES
    ('Customer A', '+00 000 000 000', 'customer-a@example.com'),
    ('Customer B', '+00 000 000 000', 'customer-b@example.com');

INSERT INTO product (name, description, price)
VALUES
    ('iPhone 14', 'Sample phone', 1000),
    ('Apple Watch 9', 'Sample watch', 500);

INSERT INTO product_photo (url, product_id)
VALUES ('phone-photo.jpg', 1), ('watch-photo.jpg', 2);

-- 1.1. Join photos and product names.
SELECT pp.url, pp.product_id, p.name
FROM product_photo AS pp
LEFT JOIN product AS p ON p.id = pp.product_id
ORDER BY pp.id;

-- 1.2. Update the two photo labels.
UPDATE product_photo SET url = 'phone-photo-2.jpg' WHERE id = 1;
UPDATE product_photo SET url = 'watch-photo-2.jpg' WHERE id = 2;

SELECT id, url, product_id
FROM product_photo
ORDER BY id;

-- 1.3. Put both products in the first customer's cart.
INSERT INTO cart (customer_id) VALUES (1);
INSERT INTO cart_product (cart_id, product_id) VALUES (1, 1), (1, 2);

-- 2.0. Show the total, including a null when a customer has no order.
SELECT c.name, SUM(p.price) AS order_total
FROM customer AS c
LEFT JOIN cart ON cart.customer_id = c.id
LEFT JOIN cart_product AS cp ON cp.cart_id = cart.id
LEFT JOIN product AS p ON p.id = cp.product_id
GROUP BY c.id, c.name
ORDER BY c.name;

-- 2.1. Display zero for customers without an order and sort by total.
SELECT c.name, COALESCE(SUM(p.price), 0) AS order_total
FROM customer AS c
LEFT JOIN cart ON cart.customer_id = c.id
LEFT JOIN cart_product AS cp ON cp.cart_id = cart.id
LEFT JOIN product AS p ON p.id = cp.product_id
GROUP BY c.id, c.name
ORDER BY order_total DESC, c.name;

-- 2.2. Select customers whose order total is positive.
SELECT c.name, SUM(p.price) AS order_total
FROM customer AS c
LEFT JOIN cart ON cart.customer_id = c.id
LEFT JOIN cart_product AS cp ON cp.cart_id = cart.id
LEFT JOIN product AS p ON p.id = cp.product_id
GROUP BY c.id, c.name
HAVING SUM(p.price) > 0
ORDER BY order_total DESC, c.name;

-- 2.3. Select the first and second customers by name.
SELECT id, name, phone, email FROM customer ORDER BY name, id LIMIT 1;
SELECT id, name, phone, email FROM customer ORDER BY name, id LIMIT 1 OFFSET 1;

COMMIT;
