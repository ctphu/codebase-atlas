---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: api

**Responsibility:** Flask blueprints that expose the HTTP endpoints for orders, refunds and customers. (CONFIRMED)
**Path(s):** `src/api/`
**Depends on:** [services](services.md), [repo](repo.md) · **Used by:** [app](app.md), [web](web.md) (over HTTP) · **External:** pkg:flask

## Files
| File | Role | Key symbols |
|---|---|---|
| src/api/orders.py | Order and refund endpoints | bp, create_order(), show_order(), refund() |
| src/api/customers.py | Customer endpoint | bp, show_customer() |

## Public surface
Full routes include the prefixes set in `src/app.py → create_app()`.
- `POST /api/orders` → `src/api/orders.py → create_order()`: body `{customer_id, items[{sku, qty, price}]}`, returns 201 `{order_id, invoice_id}`.
- `GET /api/orders/<int:order_id>` → `src/api/orders.py → show_order()`
- `POST /api/orders/invoices/<int:invoice_id>/refund` → `src/api/orders.py → refund()`: body `{reason}`, returns 204.
- `GET /api/customers/<int:cid>` → `src/api/customers.py → show_customer()`

## Tables
| Table | Access | Via |
|---|---|---|
| [orders](../db/schema.md#orders) | via-write, via-read | orders.py → insert_order(), get_order() |
| [order_items](../db/schema.md#order_items) | via-write | orders.py → insert_order() |
| [customers](../db/schema.md#customers) | via-read | customers.py → find_customer() |

Invoices and refunds are reached through [services](services.md), not directly.

## Cross-module edges
| From | Edge | To |
|---|---|---|
| src/api/orders.py → create_order() | calls | src/repo/order_repo.py → insert_order() |
| src/api/orders.py → create_order() | calls | src/services/billing.py → create_invoice_for_order() |
| src/api/orders.py → show_order() | calls | src/repo/order_repo.py → get_order() |
| src/api/orders.py → refund() | calls | src/services/billing.py → refund_invoice() |
| src/api/customers.py → show_customer() | calls | src/repo/customer_repo.py → find_customer() |

## Gotchas
- The refund endpoint lives in the orders blueprint, so its path is `/api/orders/invoices/<invoice_id>/refund`. (CONFIRMED)
- `create_order()` writes the order and then the invoice through two separate `get_conn()` connections, so they are not one transaction: if invoice creation fails, the order and its items stay. (INFERRED from psycopg2 connection semantics)
- `create_order()` checks only that `items` is non-empty; a missing `customer_id` raises `KeyError` (no handler in the module). (CONFIRMED that no handler exists)
- `refund()` catches only `ValueError`; database errors (for example a refund for an invoice id that does not exist, which fails the `refunds.invoice_id` foreign key) are not handled here. (INFERRED)
- `show_customer()` has no not-found check, unlike `show_order()`, which returns 404. (CONFIRMED)
