USE e_commerce_project;

SELECT * FROM customers Limit 10;

-- What is our total revenue so far?
SELECT round(SUM(quantity*unit_Price),2) as total_revenue from order_items;

-- How many total orders have we received?
SELECT COUNT(*) AS total_orders from orders;

-- How many total customers do we have?--
SELECT COUNT(*) AS total_customers from customers;

-- How many total products do we sell?
SELECT COUNT(*) AS total_products from products;


-- What is the average amount a customer spends per order?
SELECT ROUND(SUM(quantity*unit_price) / COUNT(DISTINCT order_id),2) AS total FROM order_items;



-- What are the top 5 best-selling products?
SELECT p.product_name



-- Which category is generating the most revenue?




-- Who are our top 5 most valuable customers?





-- How has our revenue trended month by month?





-- Which city is generating the most sales?