<!-- codebase-atlas:start -->
## Codebase Atlas

This repository has an atlas of its code and database in `docs/atlas/`. Read it before reading source code.

**Before any task or question about the code:**
1. Read `docs/atlas/INDEX.md`, then find the task in `docs/atlas/LOOKUP.md`.
2. "Who calls / uses X": search `docs/atlas/graph/edges.md` for X. "Who reads or writes table T": search `docs/atlas/db/table-usage.md` for T. Table structure: `docs/atlas/db/schema.md`, relations: `docs/atlas/db/er.md`.
3. Open only the source files the atlas points to. Do not scan or bulk-read directories to learn the structure; the atlas already has it.
4. If the atlas has no answer, search narrowly, then add what you learned to the atlas.

**After any change to code or schema** (files added, removed, renamed; public symbols, imports, routes, events, migrations, entities or SQL changed), update the affected atlas pages in the same task, following the codebase-atlas skill's UPDATE steps, and add a line to `docs/atlas/CHANGELOG.md`. Internal-only edits need no atlas change.

**Rules:** the atlas holds schema and structure only, never data rows, secrets or connection strings. Claims are marked CONFIRMED, INFERRED or UNKNOWN; confirm INFERRED claims in code before relying on them for an edit.
<!-- codebase-atlas:end -->
