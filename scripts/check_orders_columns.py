import sqlite3
con=sqlite3.connect('heaven.db')
rows=con.execute("PRAGMA table_info('orders')").fetchall()
print([r[1] for r in rows])
for r in rows:
    print(r)
con.close()
