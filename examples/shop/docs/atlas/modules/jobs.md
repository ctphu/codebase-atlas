---
atlas_page: module
updated: 2026-12-19
commit: e069dc8
---
# Module: jobs

**Responsibility:** Background job that emails reminders for overdue invoices. (CONFIRMED; "nightly" comes from the file name and README, INFERRED)
**Path(s):** `src/jobs/`
**Depends on:** [repo](repo.md) · **Used by:** nothing in the repo (entry point) · **External:** ext:smtp

## Files
| File | Role | Key symbols |
|---|---|---|
| src/jobs/nightly_reminders.py | Overdue invoice reminders | run(), send_reminder() |

## Public surface
- `src/jobs/nightly_reminders.py → run()`: for each row of `overdue_invoices()`, calls `send_reminder(email, invoice_id)`.
- `src/jobs/nightly_reminders.py → send_reminder(email, invoice_id)`: sends one mail through an SMTP server on `localhost` using the standard-library `smtplib`.

## Tables
| Table | Access | Via |
|---|---|---|
| [invoices](../db/schema.md#invoices) | via-read | nightly_reminders.py → overdue_invoices() |
| [orders](../db/schema.md#orders) | via-read | nightly_reminders.py → overdue_invoices() |
| [customers](../db/schema.md#customers) | via-read | nightly_reminders.py → overdue_invoices() |

## Cross-module edges
| From | Edge | To |
|---|---|---|
| src/jobs/nightly_reminders.py → run() | calls | src/repo/invoice_repo.py → overdue_invoices() |
| src/jobs/nightly_reminders.py → send_reminder() | calls | ext:smtp |

## Gotchas
- No scheduler, cron entry or `__main__` in the repo calls `run()`; what triggers it is UNKNOWN.
- The SMTP host (`localhost`) and the sender address are hardcoded in `send_reminder()`. (CONFIRMED)
- The job does not record that a reminder was sent, so every run mails every overdue invoice again. (CONFIRMED: no write in the job or in `overdue_invoices()`)
- One failing `sendmail` raises and stops the loop; there is no error handling. (CONFIRMED)
