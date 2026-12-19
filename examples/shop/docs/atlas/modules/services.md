---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: services

**Responsibility:** Billing rules: create an invoice for an order and refund an invoice. (CONFIRMED)
**Path(s):** `src/services/`
**Depends on:** [repo](repo.md), [shared](shared.md) · **Used by:** [api](api.md)

## Files
| File | Role | Key symbols |
|---|---|---|
| src/services/billing.py | Invoice creation and refund rules | PAYMENT_TERMS_DAYS, create_invoice_for_order(), refund_invoice() |

## Public surface
- `src/services/billing.py → create_invoice_for_order(order_id)`: sums the order's items, converts to cents, sets the due date to today + `PAYMENT_TERMS_DAYS`, inserts the invoice, returns its id.
- `src/services/billing.py → refund_invoice(invoice_id, reason)`: raises `ValueError("reason required")` when `reason` is empty, otherwise marks the invoice refunded and records the refund.
- `src/services/billing.py → PAYMENT_TERMS_DAYS`: constant, `14`.

## Tables
| Table | Access | Via |
|---|---|---|
| [order_items](../db/schema.md#order_items) | via-read | billing.py → get_order_total() |
| [invoices](../db/schema.md#invoices) | via-write | billing.py → insert_invoice(), mark_refunded() |
| [refunds](../db/schema.md#refunds) | via-write | billing.py → mark_refunded() |

## Cross-module edges
| From | Edge | To |
|---|---|---|
| src/services/billing.py → create_invoice_for_order() | calls | src/repo/order_repo.py → get_order_total() |
| src/services/billing.py → create_invoice_for_order() | calls | src/shared/money.py → to_cents() |
| src/services/billing.py → create_invoice_for_order() | calls | src/repo/invoice_repo.py → insert_invoice() |
| src/services/billing.py → refund_invoice() | calls | src/repo/invoice_repo.py → mark_refunded() |

## Gotchas
- `refund_invoice()` does not check the invoice's current status, so an invoice can be refunded more than once and gets one `refunds` row each time. (CONFIRMED: no status check in code, no unique constraint on `refunds.invoice_id`)
- The due date uses `date.today()`, the server's local date. (CONFIRMED)
