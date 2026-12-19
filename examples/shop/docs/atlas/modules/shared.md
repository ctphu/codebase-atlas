---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: shared

**Responsibility:** Cross-cutting helpers: the database connection and money conversion. (CONFIRMED)
**Path(s):** `src/shared/`
**Depends on:** nothing in the repo · **Used by:** [repo](repo.md), [services](services.md) · **External:** pkg:psycopg2

## Files
| File | Role | Key symbols |
|---|---|---|
| src/shared/db.py | PostgreSQL connection | get_conn() |
| src/shared/money.py | Money conversion | to_cents() |

## Public surface
- `src/shared/db.py → get_conn()`: `psycopg2.connect(os.environ["DATABASE_URL"])`, a new connection on every call.
- `src/shared/money.py → to_cents(amount: float) -> int`: `int(round(amount * 100))`.

## Gotchas
- `get_conn()` reads the environment variable `DATABASE_URL` and raises `KeyError` when it is unset. (CONFIRMED)
- `to_cents()` is typed `float`, but its only caller passes the result of `SUM(qty*unit_price)` over a NUMERIC column, which psycopg2 returns as `Decimal`. (INFERRED)
