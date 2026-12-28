SELECT order_id%4 bucket,count(*) FROM events GROUP BY 1;
