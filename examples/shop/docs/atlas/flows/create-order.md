---
atlas_page: flow
updated: 2026-12-19
commit: e069dc8
---
# Flow: create an order and its invoice

**Trigger(s):** `POST /api/orders`, sent by `web/checkout.js → submitOrder()` or any other client
**Archetype strategy:** request lifecycle

## Path (CONFIRMED unless marked)
1. `web/checkout.js → submitOrder(customerId, items)` sends `POST /api/orders` with JSON `{customer_id, items}`.
2. `src/app.py → create_app()` mounted the orders blueprint at `/api/orders`; `@bp.post("")` routes the request to `src/api/orders.py → create_order()`.
3. `create_order()` returns 400 if `items` is missing or empty.
4. `src/repo/order_repo.py → insert_order(customer_id, items)` inserts into `orders` (status `'new'`) and one `order_items` row per item, on its own connection; returns the order id.
5. `src/services/billing.py → create_invoice_for_order(order_id)`:
   1. `src/repo/order_repo.py → get_order_total(order_id)` reads `SUM(qty*unit_price)` from `order_items`.
   2. due date = `date.today()` + `PAYMENT_TERMS_DAYS` (14).
   3. `src/shared/money.py → to_cents(total)`.
   4. `src/repo/invoice_repo.py → insert_invoice(order_id, amount_cents, due_date)` inserts into `invoices` with status `'issued'`; returns the invoice id.
6. `create_order()` returns 201 `{order_id, invoice_id}`.

```mermaid
sequenceDiagram
  participant UI as web/checkout.js
  participant API as api/orders.py
  participant BIL as services/billing.py
  participant REPO as repo
  participant DB as PostgreSQL
  UI->>API: POST /api/orders
  API->>REPO: insert_order()
  REPO->>DB: INSERT orders, order_items
  API->>BIL: create_invoice_for_order()
  BIL->>REPO: get_order_total()
  REPO->>DB: SELECT SUM FROM order_items
  BIL->>REPO: insert_invoice()
  REPO->>DB: INSERT invoices
  API-->>UI: 201 {order_id, invoice_id}
```

## Data touched
| Step | Table / store | Access |
|---|---|---|
| 4 | orders | write |
| 4 | order_items | write |
| 5.1 | order_items | read |
| 5.4 | invoices | write |

## Failure branches (from the code's error paths)
| Where | Condition | What happens |
|---|---|---|
| `create_order()` | `items` missing or empty | 400 `{error: "items required"}` |
| `create_order()` | `customer_id` missing | `KeyError`, not handled in the code (INFERRED: Flask answers 500) |
| `insert_order()` | unknown `customer_id`, `qty <= 0`, missing item key | database or `KeyError` exception, not handled; nothing is written for that call (INFERRED: the connection block rolls back) |
| `create_invoice_for_order()` / `insert_invoice()` | any error after step 4 | not handled; the order and its items from step 4 are already committed on a separate connection, so the order is left without an invoice (INFERRED) |

## Where the trace stops
At the database. Which HTTP server runs `create_app()` is UNKNOWN.
