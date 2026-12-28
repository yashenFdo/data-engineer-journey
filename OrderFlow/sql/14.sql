SELECT day,count(*) FROM events WHERE arrival>day GROUP BY day;
