SELECT count(*) bad FROM events WHERE state NOT IN ('paid','cancelled') OR cents<0;
