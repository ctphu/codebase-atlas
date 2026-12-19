---
atlas_page: index
updated: 2026-12-19
commit: e069dc8
---
# Shop atlas

Small order and billing service: a Flask JSON API to create orders (with an automatic invoice), read orders and customers, and refund invoices, plus a job that emails reminders for overdue invoices. The README calls it a demo that is not meant to run as-is. (CONFIRMED)

## How to use this atlas
1. Find your task in [LOOKUP.md](LOOKUP.md). It lists the files to open.
2. No match: pick the module below, read its page, follow its edges.
3. "Who calls / uses X?": search `graph/edges.md` for X. "Who reads or writes table T?": search `db/table-usage.md` for T.
4. Open source files only after that, and only the ones the atlas points to.

## Stack
| Part | Technology |
|---|---|
| Backend | Python, Flask 3.0.0 (blueprints) |
| Database access | psycopg2-binary 2.9.9, raw SQL, no ORM |
| Database | PostgreSQL (version UNKNOWN) |
| Schema migrations | `migrations/V<n>__*.sql` (Flyway-style names, runner UNKNOWN) |
| Frontend | one ES module, `web/checkout.js` (fetch) |
| Mail | standard-library `smtplib`, SMTP on `localhost` |

Archetype: full-stack (backend API + a browser helper) with one background job.

## Entry points
| Kind | Path → symbol | Notes |
|---|---|---|
| App factory | `src/app.py → create_app()` | mounts `/api/orders` and `/api/customers`; how it is served is UNKNOWN |
| HTTP | `POST /api/orders` → `src/api/orders.py → create_order()` | [flow](flows/create-order.md) |
| HTTP | `GET /api/orders/<int:order_id>` → `src/api/orders.py → show_order()` | |
| HTTP | `POST /api/orders/invoices/<int:invoice_id>/refund` → `src/api/orders.py → refund()` | [flow](flows/refund-invoice.md) |
| HTTP | `GET /api/customers/<int:cid>` → `src/api/customers.py → show_customer()` | |
| Job | `src/jobs/nightly_reminders.py → run()` | trigger UNKNOWN; [flow](flows/nightly-reminders.md) |
| Browser | `web/checkout.js → submitOrder()` | exported, calls `POST /api/orders` |

## Modules
Layer modules. Business domains across them: orders, billing, customers (see [LOOKUP.md](LOOKUP.md)).

| Module | Responsibility | Page |
|---|---|---|
| app | Flask app factory, blueprint mounting | [modules/app.md](modules/app.md) |
| api | HTTP endpoints for orders, refunds, customers | [modules/api.md](modules/api.md) |
| services | Billing rules: invoice creation, refunds | [modules/services.md](modules/services.md) |
| repo | All SQL: orders, invoices, refunds, customers | [modules/repo.md](modules/repo.md) |
| shared | DB connection, money conversion | [modules/shared.md](modules/shared.md) |
| jobs | Overdue invoice reminder emails | [modules/jobs.md](modules/jobs.md) |
| web | Browser checkout call | [modules/web.md](modules/web.md) |

Graph: [graph/modules.md](graph/modules.md) · edges: [graph/edges.md](graph/edges.md)

## Database
PostgreSQL; schema replayed from migrations V1..V3; 6 tables in 4 domains (customers, orders, billing, misc; grouping INFERRED). One table, `audit_log`, has no code using it. Schema: [db/schema.md](db/schema.md) · overview ER: [db/er.md](db/er.md) · usage: [db/table-usage.md](db/table-usage.md)

## Flows
- [Create an order and its invoice](flows/create-order.md)
- [Refund an invoice](flows/refund-invoice.md)
- [Overdue invoice reminders](flows/nightly-reminders.md)

## Stats
Modules: 7 · Files mapped: 11 (plus 3 schema files) · Edges: 41 · Tables: 6 · Flows: 3 · Skipped: see [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md)
Recorded commit: `e069dc8` (e069dc8206c402aa08f6ba14d6b01d234034a5d7), 2026-12-19.
