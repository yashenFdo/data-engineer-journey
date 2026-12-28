WITH stock(qty) AS (VALUES(1),(0)) SELECT qty,qty>0 can_reserve FROM stock;
