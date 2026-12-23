"""Wholesale Stock & Billing - simple Python + SQLite core logic."""
import sqlite3
def db(path="shop.db"):
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY,name TEXT,price REAL,qty INTEGER)")
    c.execute("CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY,name TEXT,village TEXT,balance REAL DEFAULT 0)")
    c.execute("CREATE TABLE IF NOT EXISTS bills(id INTEGER PRIMARY KEY,customer_id INTEGER,total REAL,paid REAL)")
    return c
def add_product(c,name,price,qty): return c.execute("INSERT INTO products(name,price,qty) VALUES(?,?,?)",(name,price,qty)).lastrowid
def add_customer(c,name,village,balance=0): return c.execute("INSERT INTO customers(name,village,balance) VALUES(?,?,?)",(name,village,balance)).lastrowid
def create_bill(c,customer_id,product_id,qty,paid):
    p=c.execute("SELECT * FROM products WHERE id=?",(product_id,)).fetchone()
    total=p["price"]*qty
    c.execute("UPDATE products SET qty=qty-? WHERE id=?",(qty,product_id))
    c.execute("UPDATE customers SET balance=balance+? WHERE id=?",(total-paid,customer_id))
    bill=c.execute("INSERT INTO bills(customer_id,total,paid) VALUES(?,?,?)",(customer_id,total,paid)).lastrowid
    c.commit(); return {"bill_id":bill,"total":total,"balance_due":total-paid}
if __name__=="__main__": print("Wholesale stock & billing core ready")
