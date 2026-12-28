SELECT CASE WHEN order_id%2=0 THEN 0 ELSE order_id%5 END bucket,count(*) FROM events GROUP BY 1;
