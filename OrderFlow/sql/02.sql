SELECT state,count(*) FROM events WHERE cents IS NULL GROUP BY state;
