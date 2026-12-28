SELECT day,count(*) FROM events WHERE state='paid' AND day<=18 AND arrival<=18 GROUP BY day;
