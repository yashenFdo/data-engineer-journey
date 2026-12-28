SELECT region,sum(cents)/100.0 net FROM sales GROUP BY region;
