# Protocol block for CLAUDE.md / AGENTS.md

Insert the block below (everything between the markers, markers included) into the files that SKILL.md names under "Install the navigation protocol". If a block between `<!-- codebase-atlas:start -->` and `<!-- codebase-atlas:end -->` already exists, replace it in place. Translate the prose into the user's language if they write in another language; keep paths and file names as they are.

```markdown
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
```

If the skill files are not available in a later session (for example another tool that does not load skills), this block alone still makes the agent use the atlas. The UPDATE steps it mentions live in `references/update.md` of the skill folder; if that is missing, update the affected rows by hand following the page shapes already present in `docs/atlas/`.
