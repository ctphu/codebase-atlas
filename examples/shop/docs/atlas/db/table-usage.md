---
atlas_page: db-usage
updated: 2026-12-19
commit: e069dc8
---
# Table usage

All SQL is raw SQL in `src/repo/` (the data layer). Via rows name the first caller outside that layer.

| Table | Access | File → symbol | Module | Via |
|---|---|---|---|---|
| customers | via-read | src/api/customers.py → show_customer() | api | find_customer() |
| customers | via-read | src/jobs/nightly_reminders.py → run() | jobs | overdue_invoices() |
| customers | read | src/repo/customer_repo.py → find_customer() | repo | |
| customers | read | src/repo/invoice_repo.py → overdue_invoices() | repo | |
| invoices | via-read | src/jobs/nightly_reminders.py → run() | jobs | overdue_invoices() |
| invoices | write | src/repo/invoice_repo.py → insert_invoice() | repo | |
| invoices | write | src/repo/invoice_repo.py → mark_refunded() | repo | |
| invoices | read | src/repo/invoice_repo.py → overdue_invoices() | repo | |
| invoices | via-write | src/services/billing.py → create_invoice_for_order() | services | insert_invoice() |
| invoices | via-write | src/services/billing.py → refund_invoice() | services | mark_refunded() |
| order_items | via-write | src/api/orders.py → create_order() | api | insert_order() |
| order_items | read | src/repo/order_repo.py → get_order_total() | repo | |
| order_items | write | src/repo/order_repo.py → insert_order() | repo | |
| order_items | via-read | src/services/billing.py → create_invoice_for_order() | services | get_order_total() |
| orders | via-write | src/api/orders.py → create_order() | api | insert_order() |
| orders | via-read | src/api/orders.py → show_order() | api | get_order() |
| orders | via-read | src/jobs/nightly_reminders.py → run() | jobs | overdue_invoices() |
| orders | read | src/repo/invoice_repo.py → overdue_invoices() | repo | |
| orders | read | src/repo/order_repo.py → get_order() | repo | |
| orders | write | src/repo/order_repo.py → insert_order() | repo | |
| refunds | write | src/repo/invoice_repo.py → mark_refunded() | repo | |
| refunds | via-write | src/services/billing.py → refund_invoice() | services | mark_refunded() |

**Unused tables (no code found):** audit_log
**Hot tables (4+ modules, counting via rows):** none; customers, invoices, orders and order_items are each touched by 3 modules
