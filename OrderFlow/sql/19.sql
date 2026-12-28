SELECT (SELECT sum(cents) FROM raw WHERE state='paid') naive,sum(cents) correct FROM sales;
