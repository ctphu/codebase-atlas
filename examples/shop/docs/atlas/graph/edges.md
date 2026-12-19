---
atlas_page: graph-edges
updated: 2026-12-19
commit: e069dc8
---
# Edges

Standard-library imports (`os`, `datetime`, `smtplib`) are not listed; the use of `smtplib` is the `ext:smtp` row. Calls inside one file (`run()` → `send_reminder()`) are not listed. Table access is in [../db/table-usage.md](../db/table-usage.md).

| From | Edge | To | Evidence |
|---|---|---|---|
| http:GET /api/customers/<int:cid> | handled-by | src/api/customers.py → show_customer() | CONFIRMED |
| http:GET /api/orders/<int:order_id> | handled-by | src/api/orders.py → show_order() | CONFIRMED |
| http:POST /api/orders | handled-by | src/api/orders.py → create_order() | CONFIRMED |
| http:POST /api/orders/invoices/<int:invoice_id>/refund | handled-by | src/api/orders.py → refund() | CONFIRMED |
| src/api/customers.py | imports | pkg:flask | CONFIRMED |
| src/api/customers.py | imports | src/repo/customer_repo.py | CONFIRMED |
| src/api/customers.py → show_customer() | calls | src/repo/customer_repo.py → find_customer() | CONFIRMED |
| src/api/orders.py | imports | pkg:flask | CONFIRMED |
| src/api/orders.py | imports | src/repo/order_repo.py | CONFIRMED |
| src/api/orders.py | imports | src/services/billing.py | CONFIRMED |
| src/api/orders.py → create_order() | calls | src/repo/order_repo.py → insert_order() | CONFIRMED |
| src/api/orders.py → create_order() | calls | src/services/billing.py → create_invoice_for_order() | CONFIRMED |
| src/api/orders.py → refund() | calls | src/services/billing.py → refund_invoice() | CONFIRMED |
| src/api/orders.py → show_order() | calls | src/repo/order_repo.py → get_order() | CONFIRMED |
| src/app.py | imports | pkg:flask | CONFIRMED |
| src/app.py | imports | src/api/customers.py | CONFIRMED |
| src/app.py | imports | src/api/orders.py | CONFIRMED |
| src/app.py → create_app() | configures | src/api/customers.py → bp | CONFIRMED, prefix /api/customers |
| src/app.py → create_app() | configures | src/api/orders.py → bp | CONFIRMED, prefix /api/orders |
| src/jobs/nightly_reminders.py | imports | src/repo/invoice_repo.py | CONFIRMED |
| src/jobs/nightly_reminders.py → run() | calls | src/repo/invoice_repo.py → overdue_invoices() | CONFIRMED |
| src/jobs/nightly_reminders.py → send_reminder() | calls | ext:smtp | CONFIRMED, smtplib.SMTP("localhost") |
| src/repo/customer_repo.py | imports | src/shared/db.py | CONFIRMED |
| src/repo/customer_repo.py → find_customer() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/invoice_repo.py | imports | src/shared/db.py | CONFIRMED |
| src/repo/invoice_repo.py → insert_invoice() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/invoice_repo.py → mark_refunded() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/invoice_repo.py → overdue_invoices() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/order_repo.py | imports | src/shared/db.py | CONFIRMED |
| src/repo/order_repo.py → get_order() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/order_repo.py → get_order_total() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/repo/order_repo.py → insert_order() | calls | src/shared/db.py → get_conn() | CONFIRMED |
| src/services/billing.py | imports | src/repo/invoice_repo.py | CONFIRMED |
| src/services/billing.py | imports | src/repo/order_repo.py | CONFIRMED |
| src/services/billing.py | imports | src/shared/money.py | CONFIRMED |
| src/services/billing.py → create_invoice_for_order() | calls | src/repo/invoice_repo.py → insert_invoice() | CONFIRMED |
| src/services/billing.py → create_invoice_for_order() | calls | src/repo/order_repo.py → get_order_total() | CONFIRMED |
| src/services/billing.py → create_invoice_for_order() | calls | src/shared/money.py → to_cents() | CONFIRMED |
| src/services/billing.py → refund_invoice() | calls | src/repo/invoice_repo.py → mark_refunded() | CONFIRMED |
| src/shared/db.py | imports | pkg:psycopg2 | CONFIRMED |
| web/checkout.js → submitOrder() | http | http:POST /api/orders | CONFIRMED |
