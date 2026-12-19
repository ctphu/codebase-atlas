from src.shared.db import get_conn

def insert_invoice(order_id, amount_cents, due_date):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("INSERT INTO invoices (order_id, amount_cents, status, due_date) VALUES (%s,%s,'issued',%s) RETURNING id",
                    (order_id, amount_cents, due_date))
        return cur.fetchone()[0]

def mark_refunded(invoice_id, reason):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("UPDATE invoices SET status='refunded' WHERE id=%s", (invoice_id,))
        cur.execute("INSERT INTO refunds (invoice_id, reason) VALUES (%s,%s)", (invoice_id, reason))

def overdue_invoices():
    with get_conn() as c, c.cursor() as cur:
        cur.execute("SELECT i.id, cu.email FROM invoices i JOIN orders o ON o.id=i.order_id "
                    "JOIN customers cu ON cu.id=o.customer_id WHERE i.status='issued' AND i.due_date < now()")
        return cur.fetchall()
