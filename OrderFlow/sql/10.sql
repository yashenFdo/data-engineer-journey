SELECT order_id FROM sales GROUP BY order_id HAVING count(*)<>1;
