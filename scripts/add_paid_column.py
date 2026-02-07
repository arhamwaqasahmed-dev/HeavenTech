import sqlite3
con=sqlite3.connect('heaven.db')
cols=[r[1] for r in con.execute("PRAGMA table_info('orders')").fetchall()]
if 'paid_amount' not in cols:
    print('Adding paid_amount column...')
    con.execute("ALTER TABLE orders ADD COLUMN paid_amount FLOAT DEFAULT 0.0")
    con.commit()
else:
    print('paid_amount already exists')
print('Done')
con.close()
