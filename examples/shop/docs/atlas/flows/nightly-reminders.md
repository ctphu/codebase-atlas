---
atlas_page: flow
updated: 2026-12-19
commit: e069dc8
---
# Flow: overdue invoice reminders

**Trigger(s):** a call to `src/jobs/nightly_reminders.py → run()`; the scheduler that calls it is not in the repo (UNKNOWN; "nightly" from the file name and README)
**Archetype strategy:** job

## Path (CONFIRMED unless marked)
1. `src/jobs/nightly_reminders.py → run()` calls `src/repo/invoice_repo.py → overdue_invoices()`.
2. `overdue_invoices()` selects `invoices.id` and `customers.email`, joining `invoices` → `orders` → `customers`, where `invoices.status = 'issued'` and `invoices.due_date < now()`.
3. For each row, `send_reminder(email, invoice_id)` opens `smtplib.SMTP("localhost")` and sends one mail saying the invoice is overdue.

```mermaid
sequenceDiagram
  participant SCHED as Scheduler (UNKNOWN)
  participant JOB as jobs/nightly_reminders.py
  participant REPO as repo/invoice_repo.py
  participant DB as PostgreSQL
  participant SMTP as ext:smtp (localhost)
  SCHED->>JOB: run()
  JOB->>REPO: overdue_invoices()
  REPO->>DB: SELECT invoices JOIN orders JOIN customers
  loop each overdue invoice
    JOB->>SMTP: sendmail()
  end
```

## Data touched
| Step | Table / store | Access |
|---|---|---|
| 2 | invoices | read |
| 2 | orders | read (join) |
| 2 | customers | read (join, email) |
| 3 | ext:smtp | send mail |

## Failure branches (from the code's error paths)
| Where | Condition | What happens |
|---|---|---|
| `send_reminder()` | SMTP server unreachable or refuses | exception, not caught: `run()` stops and the remaining invoices get no mail |
| `overdue_invoices()` | `due_date` is NULL | invoice never selected |
| `run()` | invoice still overdue on the next run | mailed again: nothing records that a reminder was sent |

## Where the trace stops
At the SMTP server on `localhost`; delivery beyond it is outside the code.
