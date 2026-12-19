---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: web

**Responsibility:** Browser-side helper that submits an order to the API. (CONFIRMED)
**Path(s):** `web/`
**Depends on:** [api](api.md) (over HTTP) · **Used by:** nothing in the repo

## Files
| File | Role | Key symbols |
|---|---|---|
| web/checkout.js | Order submission | submitOrder() |

## Public surface
- `web/checkout.js → submitOrder(customerId, items)` (exported): `POST /api/orders` with JSON `{customer_id, items}`, returns the parsed JSON response.

## Cross-module edges
| From | Edge | To |
|---|---|---|
| web/checkout.js → submitOrder() | http | http:POST /api/orders → src/api/orders.py → create_order() |

## Gotchas
- `submitOrder()` does not check `r.ok`, so a 400 response is returned as JSON like a success. (CONFIRMED)
- No page or bundle in the repo imports `submitOrder()`. (CONFIRMED by search)
