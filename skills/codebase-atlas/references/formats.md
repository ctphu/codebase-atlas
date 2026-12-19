# Page formats

Use these shapes exactly. Sections with nothing to say are omitted, not left empty. Every page starts with the same front block so a reader knows how fresh it is.

```markdown
---
atlas_page: <index | lookup | module | graph-modules | graph-edges | db-schema | db-er | db-usage | flow | questions | changelog>
updated: YYYY-MM-DD
commit: <short hash, or "unknown">
---
```

## INDEX.md

```markdown
# <Project name> atlas

<One or two sentences: what the system is and who uses it.> (CONFIRMED | INFERRED)

## How to use this atlas
1. Find your task in [LOOKUP.md](LOOKUP.md). It lists the files to open.
2. No match: pick the module below, read its page, follow its edges.
3. "Who calls / uses X?": search `graph/edges.md` for X. "Who reads or writes table T?": search `db/table-usage.md` for T.
4. Open source files only after that, and only the ones the atlas points to.

## Stack
| Part | Technology |
|---|---|

## Entry points
| Kind | Path → symbol | Notes |
|---|---|---|

## Modules
| Module | Responsibility | Page |
|---|---|---|
| billing | Invoices, payments, refunds | [modules/billing.md](modules/billing.md) |

## Database
Engine, schema source, N tables in M domains. Overview: [db/er.md](db/er.md).

## Stats
Modules: N · Files mapped: N · Edges: N · Tables: N · Flows: N · Skipped: see OPEN-QUESTIONS.md
```

## LOOKUP.md

```markdown
# Lookup

## Tasks
| To do this | Open | Also check |
|---|---|---|
| Change the refund rule | `src/billing/refund.ts → processRefund()` | `src/billing/policy.ts → RefundPolicy`, table `refunds` |

## Symbols
| Symbol | Kind | File | Module |
|---|---|---|---|
| processRefund | function | src/billing/refund.ts | billing |

## Configuration
| Setting | Read in | Notes |
|---|---|---|
```

## modules/<module>.md

```markdown
# Module: <name>

**Responsibility:** <one sentence>. (CONFIRMED | INFERRED)
**Path(s):** `src/billing/`
**Depends on:** [payments](payments.md), [shared](shared.md) · **Used by:** [orders-api](orders-api.md) · **External:** ext:smtp, pkg:stripe

## Files
| File | Role | Key symbols |
|---|---|---|
| refund.ts | Refund workflow | processRefund(), RefundRequest |

## Public surface
Exported functions, classes, endpoints, events this module offers to others. One line each, path → symbol.

## Tables
| Table | Access | Via |
|---|---|---|
| refunds | read, write | refund.ts → RefundRepo |

## Cross-module edges
| From | Edge | To |
|---|---|---|
| refund.ts → processRefund() | calls | payments/gateway.ts → reverseCharge() |

## Gotchas
Non-obvious rules, side effects, ordering assumptions, feature flags. Each with its evidence.

## Section map (only for files over 1000 lines)
### src/billing/engine.ts (2400 lines)
| Lines | What is there |
|---|---|
| 1-120 | Types and constants |
```

Section maps are the one place line numbers are allowed; keep 5 to 12 rows per file, and refresh them in UPDATE when the file changes.

## graph/edges.md

One edge per row. Use path → symbol for symbols, plain path for file-level edges, `pkg:<name>` for external packages, `http:<METHOD> <route>` for endpoints, `topic:<name>` for queues and events, `ext:<service>` for external services reached over the network (SMTP, payment gateway, another team's API). Standard-library imports get no row, except when they reach outside the process (network, mail, message broker): record that as `ext:`, for example `ext:smtp`, not `pkg:smtplib`. In stats, "Edges" counts every row in this file.

```markdown
# Edges

| From | Edge | To | Evidence |
|---|---|---|---|
| src/orders/api.ts → createOrder() | calls | src/billing/invoice.ts → createInvoice() | CONFIRMED |
| src/orders/api.ts | imports | src/shared/money.ts | CONFIRMED |
| web/src/pages/Checkout.tsx → submit() | http | http:POST /api/orders | CONFIRMED |
| http:POST /api/orders | handled-by | src/orders/api.ts → createOrder() | CONFIRMED |
| src/billing/events.ts → publishPaid() | publishes | topic:invoice.paid | CONFIRMED |
| src/mail/worker.ts → onInvoicePaid() | consumes | topic:invoice.paid | INFERRED |
```

Edge kinds: `imports`, `calls`, `extends`, `implements`, `http`, `handled-by`, `publishes`, `consumes`, `injects` (dependency injection), `configures` (registration or wiring, such as mounting a router under a URL prefix; put the prefix in the Evidence cell). Calls to functions nobody calls still get rows; list unreachable code in `OPEN-QUESTIONS.md` under "Possibly unused code or tables". Keep rows sorted by From so updates can replace a file's block in place.

## graph/modules.md

````markdown
# Module graph

```mermaid
flowchart LR
  orders_api --> billing
  billing --> payments
  billing --> shared
```

| From module | To module | Edges | Kinds |
|---|---|---|---|
| orders-api | billing | 7 | calls, imports |

**Foundational (many dependents):** shared
**No dependents (entry points or possibly unused):** cli, legacy-export
````

## db/schema.md

```markdown
# Database schema

**Engine:** PostgreSQL 15 · **Source:** migrations V1..V48 + dump `_source/prod-2026-12.sql` · **Tables:** 42

## Domain: billing

### invoices
Purpose: one row per issued invoice. (INFERRED)

| Column | Type | Null | Default | Key | Notes |
|---|---|---|---|---|---|
| id | bigint | no | identity | PK | |
| customer_id | bigint | no | | FK → customers.id | |
| status | varchar(20) | no | 'draft' | | values: draft, issued, paid, void (from enum InvoiceStatus) |

Indexes: `ix_invoices_customer (customer_id)` · Unique: none · Checks: `amount >= 0`

## Views, procedures, functions
| Name | Kind | Purpose | Tables |
|---|---|---|---|
```

## db/er.md

````markdown
# ER diagrams

## Overview
```mermaid
erDiagram
  customers ||--o{ invoices : "has"
  invoices ||--o{ invoice_lines : "contains"
```

## Domain: billing
```mermaid
erDiagram
  invoices {
    bigint id PK
    bigint customer_id FK
  }
  invoices ||--o{ invoice_lines : "contains"
```
````

## db/table-usage.md

```markdown
# Table usage

| Table | Access | File → symbol | Module | Via |
|---|---|---|---|---|
| invoices | write | src/repo/invoice_repo.ts → insertInvoice() | repo | |
| invoices | via-write | src/billing/invoice.ts → createInvoice() | billing | insertInvoice() |
| invoices | read | src/reports/monthly.ts → buildReport() | reports | |

**Unused tables (no code found):** legacy_import_log
**Hot tables (4+ modules, counting via rows):** customers
```

Keep rows sorted by Table, then File.

## flows/<flow>.md

````markdown
# Flow: <name>

**Trigger(s):** <user action, request, schedule or message; list each if a flow has more than one>
**Archetype strategy:** <request lifecycle | render path | job | record through stages>

## Path (CONFIRMED unless marked)
1. `web/src/pages/Checkout.tsx → submit()` sends POST /api/orders
2. `src/orders/api.ts → createOrder()` validates, opens transaction
3. `src/billing/invoice.ts → createInvoice()` writes `invoices`, `invoice_lines`
4. ...

```mermaid
sequenceDiagram
  participant UI
  participant API
  participant DB
  UI->>API: POST /api/orders
  API->>DB: insert orders, invoices
```

## Data touched
| Step | Table / store | Access |
|---|---|---|

## Failure branches (from the code's error paths)
| Where | Condition | What happens |
|---|---|---|

## Where the trace stops
<the point evidence ends, and why>
````

## OPEN-QUESTIONS.md

```markdown
# Open questions

## Not explored
## Unresolved (dynamic dispatch, reflection, config-driven wiring)
## Inferred claims worth confirming
## Possibly unused code or tables
## Schema drift (sources disagree)
```

## CHANGELOG.md

```markdown
# Atlas changelog

## YYYY-MM-DD · commit abc1234 · INIT | UPDATE | DB
- What was built or changed, which pages, why
- In progress: <modules not yet done, if the session was interrupted>
```

Newest entry on top.
