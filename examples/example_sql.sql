-- Example SQL Code - Test the Universal Code Explainer

-- Select all users
SELECT * FROM users;

-- Select specific columns with condition
SELECT name, age FROM users WHERE age > 18;

-- Select with ordering
SELECT name, email FROM customers ORDER BY name ASC;

-- Select with join
SELECT orders.id, customers.name 
FROM orders 
JOIN customers ON orders.customer_id = customers.id;

-- Insert new record
INSERT INTO users (name, email, age) VALUES ('Alice', 'alice@example.com', 25);

-- Update records
UPDATE users SET age = 26 WHERE name = 'Alice';

-- Delete records
DELETE FROM users WHERE age < 18;

-- Create table
CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    price DECIMAL(10, 2)
);

-- Select with aggregation
SELECT category, COUNT(*) as total, AVG(price) as avg_price
FROM products
GROUP BY category
HAVING COUNT(*) > 5;
