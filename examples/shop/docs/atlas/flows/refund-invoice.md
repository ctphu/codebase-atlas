---
atlas_page: flow
updated: 2026-12-19
commit: e069dc8
---
# Flow: refund an invoice

**Trigger(s):** `POST /api/orders/invoices/<int:invoice_id>/refund` with JSON `{reason}`
**Archetype strategy:** request lifecycle

## Path (CONFIRMED unless marked)
1. The orders blueprint (prefix `/api/orders`) routes `@bp.post("/invoices/<int:invoice_id>/refund")` to `src/api/orders.py → refund(invoice_id)`. A missing body becomes `{}`.
2. `src/services/billing.py → refund_invoice(invoice_id, reason)` raises `ValueError("reason required")` when `reason` is empty.
3. `src/repo/invoice_repo.py → mark_refunded(invoice_id, reason)` runs `UPDATE invoices SET status='refunded'` and `INSERT INTO refunds` in one connection block (one transaction, INFERRED from psycopg2 semantics).
4. `refund()` returns 204 with an empty body.

```mermaid
sequenceDiagram
  participant C as Client
  participant API as api/orders.py
  participant BIL as services/billing.py
  participant REPO as repo/invoice_repo.py
  participant DB as PostgreSQL
  C->>API: POST /api/orders/invoices/{id}/refund
  API->>BIL: refund_invoice()
  BIL->>REPO: mark_refunded()
  REPO->>DB: UPDATE invoices, INSERT refunds
  API-->>C: 204
```

## Data touched
| Step | Table / store | Access |
|---|---|---|
| 3 | invoices | write (UPDATE status) |
| 3 | refunds | write (INSERT) |

## Failure branches (from the code's error paths)
| Where | Condition | What happens |
|---|---|---|
| `refund_invoice()` | `reason` missing or empty | `ValueError`, caught in `refund()`: 400 `{error: "reason required"}` |
| `mark_refunded()` | invoice id does not exist | UPDATE changes 0 rows, the INSERT fails the `refunds.invoice_id` foreign key; the exception is not caught by `refund()` (INFERRED: 500) |
| `refund_invoice()` | invoice already refunded | no check: status is set again and a second `refunds` row is added (CONFIRMED) |

## Where the trace stops
At the database. No payment provider is called: the refund is recorded only, no money is moved by this code. (CONFIRMED: no external call in the path)
