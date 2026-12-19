---
atlas_page: questions
updated: 2026-12-19
commit: e069dc8
---
# Open questions

## Not explored
- Nothing skipped: all 11 source files, 3 migrations, `README.md` and `requirements.txt` were read. `.claude/` (agent skills) is tooling, not application code, and is not mapped.
- No tests, Dockerfile, CI config or deployment files exist in the repo.

## Unresolved (dynamic dispatch, reflection, config-driven wiring)
- How the app is served: nothing calls `src/app.py → create_app()` (no WSGI module, no `__main__`). UNKNOWN.
- What triggers `src/jobs/nightly_reminders.py → run()`: no scheduler, cron file or entry script. UNKNOWN.
- Which tool applies `migrations/V*.sql` (the names follow Flyway's pattern, but there is no Flyway config). UNKNOWN.
- Where `web/checkout.js → submitOrder()` is used: no HTML page or bundler config in the repo.

## Inferred claims worth confirming
- Order and invoice creation are not atomic: `insert_order()` and `insert_invoice()` use separate `get_conn()` connections, so a failure in invoicing leaves an order without an invoice (psycopg2 `with conn` commits per block).
- `mark_refunded()`'s UPDATE and INSERT commit together (same `with get_conn()` block).
- Connections from `get_conn()` are never closed (`with conn` in psycopg2 ends the transaction, not the connection).
- Unhandled exceptions (`KeyError` for a missing `customer_id`, database errors in `refund()`) become HTTP 500 through Flask's default handler.
- `to_cents()` receives a `Decimal`, not the `float` its annotation says.
- The repo has no `__init__.py`; `from src....` imports rely on namespace packages and running from the repo root.
- `show_customer()` returns JSON `null` with status 200 for an unknown id.

## Possibly unused code or tables
- Table `audit_log`: no code reads or writes it.
- Columns `orders.created_at` and `refunds.created_at`: written only by their defaults, never read.
- `create_app()`, `run()` and `submitOrder()` have no callers in the repo; they are entry points, see above.

## Schema drift (sources disagree)
- Only migrations are available, so drift from the live database cannot be checked. A schema-only export dropped into `docs/atlas/db/_source/` would allow it.
- `invoices.due_date` is nullable; rows created before V3 (if any) have no due date and are never reminded by `overdue_invoices()`.
