SELECT order_id,count(*) n FROM events GROUP BY order_id HAVING count(*)>1 ORDER BY order_id LIMIT 8;
