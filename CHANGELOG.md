# Changelog

## 0.1.0 (2026-12-19)

First public release.

- Skill `codebase-atlas`: INIT, UPDATE, DB, QUERY and CHECK modes.
- Atlas pages: INDEX, LOOKUP, module pages, file/symbol edge list, module graph, data dictionary, ER diagrams, table usage (direct and via rows), flows, open questions, changelog.
- Database schema from migrations (Flyway, Liquibase, EF Core, Django, Rails, Alembic, Laravel, Prisma, golang-migrate and others), ORM models, DDL files and SQL in code, plus user-supplied DDL dumps in `docs/atlas/db/_source/`.
- Navigation protocol block for `CLAUDE.md` and `AGENTS.md`.
- Example: `examples/shop`, a small Flask and PostgreSQL app with its generated atlas.
