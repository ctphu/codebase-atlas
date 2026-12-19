from src.shared.db import get_conn
def find_customer(cid):
    with get_conn() as c, c.cursor() as cur:
        cur.execute("SELECT id, name, email FROM customers WHERE id=%s", (cid,))
        return cur.fetchone()
