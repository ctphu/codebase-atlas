from src.shared.db import get_conn

def insert_order(customer_id, items):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("INSERT INTO orders (customer_id, status) VALUES (%s, 'new') RETURNING id", (customer_id,))
        oid = cur.fetchone()[0]
        for it in items:
            cur.execute("INSERT INTO order_items (order_id, sku, qty, unit_price) VALUES (%s,%s,%s,%s)",
                        (oid, it["sku"], it["qty"], it["price"]))
        return oid

def get_order(order_id):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("SELECT id, customer_id, status FROM orders WHERE id=%s", (order_id,))
        return cur.fetchone()

def get_order_total(order_id):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("SELECT SUM(qty*unit_price) FROM order_items WHERE order_id=%s", (order_id,))
        return cur.fetchone()[0]
