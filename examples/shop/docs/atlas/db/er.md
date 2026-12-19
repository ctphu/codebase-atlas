---
atlas_page: db-er
updated: 2026-12-19
commit: e069dc8
---
# ER diagrams

Cardinality comes from the foreign keys in the migrations; every relation below is a real FK (none are ORM-only). Types are shown without length or precision; full types are in [schema.md](schema.md). Relationship labels are descriptive wording, not names from the schema.

## Overview
`audit_log` has no relations and appears only in its domain diagram.

```mermaid
erDiagram
  customers ||--o{ orders : "places"
  orders ||--o{ order_items : "contains"
  orders ||--o| invoices : "is billed by"
  invoices ||--o{ refunds : "is refunded by"
```

## Domain: customers
```mermaid
erDiagram
  customers {
    bigserial id PK
    varchar name
    varchar email UK
  }
```

## Domain: orders
`orders.customer_id` points to `customers` (domain customers).

```mermaid
erDiagram
  orders {
    bigserial id PK
    bigint customer_id FK
    varchar status
    timestamp created_at
  }
  order_items {
    bigserial id PK
    bigint order_id FK
    varchar sku
    int qty
    numeric unit_price
  }
  orders ||--o{ order_items : "contains"
```

## Domain: billing
`invoices.order_id` points to `orders` (domain orders), one-to-one because it is UNIQUE.

```mermaid
erDiagram
  invoices {
    bigserial id PK
    bigint order_id FK, UK
    bigint amount_cents
    varchar status
    date due_date
  }
  refunds {
    bigserial id PK
    bigint invoice_id FK
    text reason
    timestamp created_at
  }
  invoices ||--o{ refunds : "is refunded by"
```

## Domain: misc
```mermaid
erDiagram
  audit_log {
    bigserial id PK
    varchar entity
    text payload
  }
```
