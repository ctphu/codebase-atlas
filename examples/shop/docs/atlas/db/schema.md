---
atlas_page: db-schema
updated: 2026-12-19
commit: e069dc8
---
# Database schema

**Engine:** PostgreSQL, version UNKNOWN (BIGSERIAL DDL, psycopg2 driver, README) · **Source:** migrations `migrations/V1__init.sql`..`V3__invoice_due_date.sql` replayed in order (Flyway-style names; the tool that applies them is not in the repo); no dump in `_source/` · **Tables:** 6

Domain grouping is INFERRED from table names, foreign keys and the repo file names (`order_repo.py`, `invoice_repo.py`, `customer_repo.py`, `services/billing.py`); the code is organised by layer, not by domain. No views, procedures, functions, triggers or enum types are defined in the migrations.

## Domain: customers

### customers
Purpose: one row per customer, with the email used for invoice reminders. (INFERRED)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| name | VARCHAR(200) | no | | | |
| email | VARCHAR(200) | no | | UQ | read by `overdue_invoices()` for reminders |

Indexes: none declared; PK and UNIQUE (email) get the indexes PostgreSQL creates for them · Unique: email · Checks: none
History: V3 added `phone VARCHAR(30)` and dropped it in the same migration; it is not in the final state.

## Domain: orders

### orders
Purpose: one row per order placed by a customer. (INFERRED)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| customer_id | BIGINT | no | | FK → customers.id | |
| status | VARCHAR(20) | no | 'new' | | values seen in code: 'new' (`insert_order()`); no enum or check |
| created_at | TIMESTAMP | no | now() | | not read by any code |

Indexes: none declared (no index on `customer_id`) · Unique: none · Checks: none

### order_items
Purpose: line items of an order. (INFERRED)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| order_id | BIGINT | no | | FK → orders.id | |
| sku | VARCHAR(50) | no | | | |
| qty | INT | no | | | check `qty > 0` |
| unit_price | NUMERIC(12,2) | no | | | filled from the request item's `price` key |

Indexes: none declared (no index on `order_id`) · Unique: none · Checks: `qty > 0`

## Domain: billing

### invoices
Purpose: the invoice for an order, at most one per order. (INFERRED from the UNIQUE on `order_id`)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| order_id | BIGINT | no | | UQ, FK → orders.id | |
| amount_cents | BIGINT | no | | | order total in cents, from `to_cents()` |
| status | VARCHAR(20) | no | | | no default; values seen in code: 'issued' (`insert_invoice()`), 'refunded' (`mark_refunded()`) |
| due_date | DATE | yes | | | added in V3; set to today + 14 days by `create_invoice_for_order()` |

Indexes: none declared; UNIQUE (order_id) gets the index PostgreSQL creates for it · Unique: order_id · Checks: none

### refunds
Purpose: one row per refund of an invoice, with its reason. (INFERRED)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| invoice_id | BIGINT | no | | FK → invoices.id | not unique: several refunds per invoice are allowed |
| reason | TEXT | no | | | |
| created_at | TIMESTAMP | no | now() | | not read by any code |

Indexes: `ix_refunds_invoice (invoice_id)` · Unique: none · Checks: none

## Domain: misc

### audit_log
Purpose: UNKNOWN; the name suggests an audit trail, but no code reads or writes it.

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | BIGSERIAL | no | sequence | PK | |
| entity | VARCHAR(50) | yes | | | |
| payload | TEXT | yes | | | |

Indexes: none declared · Unique: none · Checks: none
