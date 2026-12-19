---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: app

**Responsibility:** Flask application factory that mounts the HTTP blueprints under their URL prefixes. (CONFIRMED)
**Path(s):** `src/app.py`
**Depends on:** [api](api.md) · **Used by:** nothing in the repo (entry point) · **External:** pkg:flask

## Files
| File | Role | Key symbols |
|---|---|---|
| src/app.py | App factory, blueprint registration | create_app() |

## Public surface
- `src/app.py → create_app()`: builds the `Flask` app and registers `src/api/orders.py → bp` at `/api/orders` and `src/api/customers.py → bp` at `/api/customers`.

## Cross-module edges
| From | Edge | To |
|---|---|---|
| src/app.py → create_app() | configures | src/api/orders.py → bp (prefix /api/orders) |
| src/app.py → create_app() | configures | src/api/customers.py → bp (prefix /api/customers) |

## Gotchas
- Nothing in the repo calls `create_app()` (no WSGI file, no `__main__`). How the app is started is UNKNOWN; see [OPEN-QUESTIONS.md](../OPEN-QUESTIONS.md).
- Imports use the `src.` package path but the repo has no `__init__.py` files, so the code relies on namespace packages and on running from the repo root. (INFERRED)
