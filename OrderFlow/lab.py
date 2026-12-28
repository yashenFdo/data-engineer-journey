"""Offline lab. Python 3.10+. Source events are synthetic. No network calls."""
from pathlib import Path
import sqlite3, csv, sys
from random import Random
home=Path(__file__).resolve().parent
def generate():
    r=Random(42)
    rows=[]
    for i in range(1,10001):
        day=1+(i-1)//400
        amount=r.randint(5,200)*100
        region=r.choice(['South','West','North','East'])
        rows.append((i,i,i%800,day,day+int(i%13==0)*3,region,'paid',amount if i%100 else None))
        if i%10==0:
            rows.append((10000+i,i,i%800,day+1,day+1,region,'cancelled',amount))
    rows+=rows[:200]
    r.shuffle(rows)
    return rows
def setup():
    db=sqlite3.connect(':memory:')
    db.executescript("""
    CREATE TABLE raw(event_id INT,order_id INT,customer_id INT,day INT,arrival INT,region TEXT,state TEXT,cents INT);
    CREATE VIEW events AS SELECT DISTINCT * FROM raw;
    CREATE VIEW latest AS SELECT * FROM (SELECT *,ROW_NUMBER() OVER(PARTITION BY order_id ORDER BY day DESC,event_id DESC) rn FROM events) WHERE rn=1;
    CREATE VIEW sales AS SELECT * FROM latest WHERE state='paid' AND cents IS NOT NULL;
    """)
    db.executemany('INSERT INTO raw VALUES(?,?,?,?,?,?,?,?)',generate())
    return db
def check(db):
    def metrics():
        return db.execute('SELECT count(*),sum(cents) FROM sales').fetchone()
    assert db.execute('SELECT count(*) FROM raw').fetchone()[0]==11200
    assert db.execute('SELECT count(*) FROM events').fetchone()[0]==11000
    assert db.execute('SELECT count(*) FROM latest').fetchone()[0]==10000
    assert db.execute('SELECT count(*) FROM events WHERE cents IS NULL').fetchone()[0]==100
    assert db.execute('SELECT count(*) FROM events WHERE arrival>day').fetchone()[0]==769
    before=metrics()
    assert before[0]==9000
    db.execute('INSERT INTO raw SELECT * FROM raw')
    assert metrics()==before
    print('PASS | full replay unchanged | active orders, net cents:',before)
if __name__=='__main__':
    db=setup()
    arg=sys.argv[1] if len(sys.argv)>1 else '1'
    if arg=='test': check(db)
    elif arg=='export':
        cur=db.execute('SELECT * FROM raw')
        with (home/'events.csv').open('w',newline='') as file:
            writer=csv.writer(file); writer.writerow([d[0] for d in cur.description]); writer.writerows(cur)
        print('Wrote events.csv')
    else:
        path=home/'sql'/('%02d.sql'%int(arg))
        cur=db.execute(path.read_text(encoding='utf8'))
        print(' | '.join(d[0] for d in cur.description))
        for row in cur.fetchmany(30): print(' | '.join(map(str,row)))
