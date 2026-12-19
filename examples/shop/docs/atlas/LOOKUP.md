---
atlas_page: lookup
updated: 2026-12-19
commit: e069dc8
---
# Lookup

Business domains (the code is organised by layer): **orders** (orders, order_items), **billing** (invoices, refunds, reminders), **customers**.

## Tasks
| To do this | Open | Also check |
|---|---|---|
| Add a field to the create-order request | `src/api/orders.py → create_order()` | `src/repo/order_repo.py → insert_order()`, `web/checkout.js → submitOrder()`, new migration in `migrations/` |
| Add a column to orders or order items | new `migrations/V4__*.sql` | `src/repo/order_repo.py → insert_order()`, `get_order()`, [db/schema.md](db/schema.md#orders) |
| Change what GET /api/orders/<id> returns | `src/repo/order_repo.py → get_order()` | `src/api/orders.py → show_order()` |
| Change order validation | `src/api/orders.py → create_order()` | table check `order_items.qty > 0` in `migrations/V1__init.sql` |
| Add an order status | `src/repo/order_repo.py → insert_order()` | `orders.status` has no enum or check ([db/schema.md](db/schema.md#orders)) |
| Change how the invoice amount is computed | `src/services/billing.py → create_invoice_for_order()` | `src/repo/order_repo.py → get_order_total()`, `src/shared/money.py → to_cents()` |
| Change payment terms (due date) | `src/services/billing.py → PAYMENT_TERMS_DAYS` | `src/repo/invoice_repo.py → overdue_invoices()` |
| Make order + invoice creation one transaction | `src/api/orders.py → create_order()` | `src/repo/order_repo.py → insert_order()`, `src/repo/invoice_repo.py → insert_invoice()`, `src/shared/db.py → get_conn()`, [flows/create-order.md](flows/create-order.md) |
| Change the refund rule (for example block a second refund) | `src/services/billing.py → refund_invoice()` | `src/repo/invoice_repo.py → mark_refunded()`, table `refunds` |
| Change the refund endpoint or its errors | `src/api/orders.py → refund()` | [flows/refund-invoice.md](flows/refund-invoice.md) |
| Add an invoice status | `src/repo/invoice_repo.py` (status literals in `insert_invoice()`, `mark_refunded()`, `overdue_invoices()`) | `invoices.status` has no enum or check |
| Change which invoices count as overdue | `src/repo/invoice_repo.py → overdue_invoices()` | `src/jobs/nightly_reminders.py → run()` |
| Change the reminder email | `src/jobs/nightly_reminders.py → send_reminder()` | [flows/nightly-reminders.md](flows/nightly-reminders.md) |
| Add a customer endpoint or field | `src/api/customers.py` | `src/repo/customer_repo.py → find_customer()`, table `customers` |
| Return 404 for an unknown customer | `src/api/customers.py → show_customer()` | compare `src/api/orders.py → show_order()` |
| Add a new blueprint / URL prefix | `src/app.py → create_app()` | `src/api/` |
| Change the database connection | `src/shared/db.py → get_conn()` | env `DATABASE_URL` |
| Change the checkout call in the browser | `web/checkout.js → submitOrder()` | `src/api/orders.py → create_order()` |
| Start using the `audit_log` table | `migrations/V1__init.sql` (definition) | no code uses it yet; see [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) |

## Symbols
| Symbol | Kind | File | Module |
|---|---|---|---|
| bp | Blueprint "customers" | src/api/customers.py | api |
| bp | Blueprint "orders" | src/api/orders.py | api |
| create_app | function | src/app.py | app |
| create_invoice_for_order | function | src/services/billing.py | services |
| create_order | route handler | src/api/orders.py | api |
| find_customer | function | src/repo/customer_repo.py | repo |
| get_conn | function | src/shared/db.py | shared |
| get_order | function | src/repo/order_repo.py | repo |
| get_order_total | function | src/repo/order_repo.py | repo |
| insert_invoice | function | src/repo/invoice_repo.py | repo |
| insert_order | function | src/repo/order_repo.py | repo |
| mark_refunded | function | src/repo/invoice_repo.py | repo |
| overdue_invoices | function | src/repo/invoice_repo.py | repo |
| PAYMENT_TERMS_DAYS | constant (14) | src/services/billing.py | services |
| refund | route handler | src/api/orders.py | api |
| refund_invoice | function | src/services/billing.py | services |
| run | function (job entry) | src/jobs/nightly_reminders.py | jobs |
| send_reminder | function | src/jobs/nightly_reminders.py | jobs |
| show_customer | route handler | src/api/customers.py | api |
| show_order | route handler | src/api/orders.py | api |
| submitOrder | exported function | web/checkout.js | web |
| to_cents | function | src/shared/money.py | shared |

## Configuration
| Setting | Read in | Notes |
|---|---|---|
| `DATABASE_URL` (env) | `src/shared/db.py → get_conn()` | required; `KeyError` if unset. Value not recorded here |
| `PAYMENT_TERMS_DAYS` | `src/services/billing.py` | constant 14, not configurable |
| URL prefixes `/api/orders`, `/api/customers` | `src/app.py → create_app()` | |
| SMTP host `localhost` and sender address | `src/jobs/nightly_reminders.py → send_reminder()` | hardcoded |
| Dependencies | `requirements.txt` | flask==3.0.0, psycopg2-binary==2.9.9 |
