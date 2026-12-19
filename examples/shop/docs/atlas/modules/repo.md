---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: repo

**Responsibility:** Data-access layer: every SQL statement in the application lives here, as raw SQL through psycopg2. (CONFIRMED)
**Path(s):** `src/repo/`
**Depends on:** [shared](shared.md) · **Used by:** [api](api.md), [services](services.md), [jobs](jobs.md)

## Files
| File | Role | Key symbols |
|---|---|---|
| src/repo/order_repo.py | Orders and order items | insert_order(), get_order(), get_order_total() |
| src/repo/invoice_repo.py | Invoices, refunds, overdue query | insert_invoice(), mark_refunded(), overdue_invoices() |
| src/repo/customer_repo.py | Customers | find_customer() |

## Public surface
- `src/repo/order_repo.py → insert_order(customer_id, items)`: inserts the order with status `'new'` and one `order_items` row per item; returns the order id.
- `src/repo/order_repo.py → get_order(order_id)`: returns `(id, customer_id, status)` or `None`.
- `src/repo/order_repo.py → get_order_total(order_id)`: `SUM(qty*unit_price)` over the order's items.
- `src/repo/invoice_repo.py → insert_invoice(order_id, amount_cents, due_date)`: inserts with status `'issued'`; returns the invoice id.
- `src/repo/invoice_repo.py → mark_refunded(invoice_id, reason)`: sets the invoice status to `'refunded'` and inserts a `refunds` row.
- `src/repo/invoice_repo.py → overdue_invoices()`: `(invoice id, customer email)` for invoices with status `'issued'` and `due_date < now()`.
- `src/repo/customer_repo.py → find_customer(cid)`: returns `(id, name, email)` or `None`.

## Tables
| Table | Access | Via |
|---|---|---|
| [orders](../db/schema.md#orders) | write, read | order_repo.py → insert_order(), get_order(); invoice_repo.py → overdue_invoices() (join) |
| [order_items](../db/schema.md#order_items) | write, read | order_repo.py → insert_order(), get_order_total() |
| [invoices](../db/schema.md#invoices) | write, read | invoice_repo.py → insert_invoice(), mark_refunded(), overdue_invoices() |
| [refunds](../db/schema.md#refunds) | write | invoice_repo.py → mark_refunded() |
| [customers](../db/schema.md#customers) | read | customer_repo.py → find_customer(); invoice_repo.py → overdue_invoices() (join) |

## Cross-module edges
| From | Edge | To |
|---|---|---|
| src/repo/customer_repo.py → find_customer() | calls | src/shared/db.py → get_conn() |
| src/repo/invoice_repo.py → insert_invoice() | calls | src/shared/db.py → get_conn() |
| src/repo/invoice_repo.py → mark_refunded() | calls | src/shared/db.py → get_conn() |
| src/repo/invoice_repo.py → overdue_invoices() | calls | src/shared/db.py → get_conn() |
| src/repo/order_repo.py → insert_order() | calls | src/shared/db.py → get_conn() |
| src/repo/order_repo.py → get_order() | calls | src/shared/db.py → get_conn() |
| src/repo/order_repo.py → get_order_total() | calls | src/shared/db.py → get_conn() |

## Gotchas
- `insert_order()` reads the item price from the request key `price` and stores it in `order_items.unit_price`. (CONFIRMED)
- `mark_refunded()` runs its UPDATE and INSERT inside one `with get_conn() as c` block, so they commit together. (INFERRED from psycopg2: the connection context manager commits on success and rolls back on error)
- `with get_conn() as c` does not close the connection in psycopg2; each call opens a new connection. (INFERRED)
- `overdue_invoices()` skips invoices whose `due_date` is NULL (the column is nullable since V3). (CONFIRMED from the SQL `i.due_date < now()`)
