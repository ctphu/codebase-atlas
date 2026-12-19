---
atlas_page: graph-modules
updated: 2026-12-19
commit: e069dc8
---
# Module graph

```mermaid
flowchart LR
  web -. "http POST /api/orders" .-> api
  app --> api
  api --> services
  api --> repo
  services --> repo
  services --> shared
  jobs --> repo
  repo --> shared
  repo --> db[(PostgreSQL)]
  jobs --> smtp([ext:smtp])
```

| From module | To module | Edges | Kinds |
|---|---|---|---|
| app | api | 4 | imports, configures |
| api | repo | 5 | imports, calls |
| api | services | 3 | imports, calls |
| jobs | repo | 2 | imports, calls |
| repo | shared | 10 | imports, calls |
| services | repo | 5 | imports, calls |
| services | shared | 2 | imports, calls |
| web | api | 1 | http (resolved by a handled-by row) |

External: api → pkg:flask (2), app → pkg:flask (1), shared → pkg:psycopg2 (1), jobs → ext:smtp (1). The 4 `handled-by` rows in [edges.md](edges.md) map routes to api handlers. 32 module edges + 5 external + 4 handled-by = 41 rows in edges.md.

**Foundational (many dependents):** repo (api, services, jobs), shared (repo, services)
**No dependents (entry points or possibly unused):** app (`create_app()`), jobs (`run()`), web (`submitOrder()`); nothing in the repo calls any of the three.
