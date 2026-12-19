---
name: codebase-atlas
description: Build and maintain a persistent, grep-friendly atlas of a code repository and its database (module maps, a file and symbol dependency graph, an ER diagram, a data dictionary, which code reads and writes which table, key request flows) as plain Markdown under docs/atlas/, then answer later questions from the atlas instead of re-reading source. Use when the user says "map this repo", "index the codebase", "build the atlas", "update the atlas", "map the database", "where is X", "who calls X", "what touches table Y", "impact of changing Z", or opens an unfamiliar repository. Pure instructions, no scripts or installs needed.
---

# Codebase Atlas

Read the repository and its database schema once, write what you learned as Markdown files under `docs/atlas/`, and from then on answer questions by reading the atlas first and opening only the source files it points to. After code changes, update only the atlas pages the change touched.

This skill is pure instructions. It needs nothing but the agent's own file tools (read, list, search, write). Use git through a shell only if the environment allows it; every step has a fallback without it.

## Modes

Resolve the mode before any work. If you reply to the user before starting, say which mode is running in that first line.

| Mode | Trigger | What to do |
|---|---|---|
| INIT | No `docs/atlas/INDEX.md`, or "map this repo", "build the atlas" | Read `references/init.md` and follow it. Then `references/database.md` for the database part. |
| UPDATE | Atlas exists and code changed, or "update the atlas" | Read `references/update.md` and follow it. |
| DB | "map the database", "add the schema", a new schema dump was dropped in | Read `references/database.md` and run only the database part. |
| QUERY | Any question about the code or data when the atlas exists | Read `references/query.md`. Answer from the atlas, open source only to confirm. |
| CHECK | "is the atlas up to date?" | Run the staleness check in `references/update.md`, report drift, write nothing. |

Default resolution: atlas missing → INIT. Atlas present and the user asks a question → QUERY. Atlas present and the user just finished a change → UPDATE. Ambiguous and costly → ask one short question.

## What the atlas looks like

```
docs/atlas/
├── INDEX.md              Entry point: purpose, stack, stats, recorded commit, how to navigate
├── LOOKUP.md             "I want to X → open Y" task table + symbol index (symbol → file)
├── modules/
│   └── <module>.md       One page per module/directory: responsibility, files, key symbols, edges
├── graph/
│   ├── modules.md        Mermaid diagram of modules + module-level edge table
│   └── edges.md          File/symbol-level edge list, ONE EDGE PER ROW (grep this)
├── db/
│   ├── schema.md         Every table: columns, types, keys, indexes, constraints
│   ├── er.md             Mermaid erDiagram (split per domain if large)
│   ├── table-usage.md    Table → code that reads/writes it, ONE ROW PER (table, file)
│   └── _source/          Optional: schema dumps the user drops in (DDL exported from their DB tool)
├── flows/
│   └── <flow>.md         3 to 6 key request/job flows traced end to end, down to the tables
├── OPEN-QUESTIONS.md     What is unknown, unexplored, or only inferred
└── CHANGELOG.md          Dated log of atlas builds/updates with the commit each one matches
```

Exact page formats are in `references/formats.md`. Follow them: later sessions and grep rely on the fixed shapes.

## Core rules

1. **Atlas first, source second.** When the atlas exists, start every code question from `INDEX.md` → `LOOKUP.md` → the module page → `graph/edges.md` or `db/table-usage.md`. Open source files only when the atlas points to them, or to confirm before editing.
2. **Evidence labels.** Mark claims `CONFIRMED` (read in code), `INFERRED` (strongly suggested, not proven) or `UNKNOWN`. Never present an inference as fact. Never invent a module, table, column or call that you did not see.
3. **Anchor on path + symbol, not line numbers.** Write `src/billing/refund.ts → processRefund()`. Line numbers rot on the next edit. Exception: the optional section map for files over 1000 lines (see `formats.md`).
4. **One fact per row in graph tables.** `graph/edges.md` and `db/table-usage.md` are line-oriented so that a single search answers "who calls X" or "who writes table Y" without reading anything else.
5. **Keep pages small.** A module page should stay under about 150 lines. Split a big module into child pages rather than growing one page. The atlas is an index, not a copy of the code: no code snippets longer than a signature.
6. **Never change application code** while building or updating the atlas. Write only under `docs/atlas/` and the protocol block in `CLAUDE.md` / `AGENTS.md`.
7. **Read-only on databases.** If a live database tool happens to be available, run only metadata reads (catalog / information_schema queries). Never run INSERT, UPDATE, DELETE, DDL, or anything that changes data. Never copy row data into the atlas; schema only. Never write passwords, connection strings or secrets into the atlas.
8. **Language.** Write prose in the language the user writes to you in. Keep identifiers, paths, table and column names exactly as in the code.
9. **Honest edges.** Say what you skipped (directories, generated code, dynamic dispatch you could not resolve) in `OPEN-QUESTIONS.md`. A map that looks complete but is not is worse than one that shows its gaps.

## Install the navigation protocol

At the end of INIT, add the block from `references/claude-md-block.md` to the project's agent instruction files:

- Add it to every one of `CLAUDE.md` and `AGENTS.md` that already exists.
- If neither exists, create `CLAUDE.md`. Also create `AGENTS.md` when the repo shows other agents are used (`.github/copilot-instructions.md`, `.cursor/`, `.agents/`, `.codex/`), and mention to the user that it can be added later.
- An existing block is the text between `<!-- codebase-atlas:start -->` and `<!-- codebase-atlas:end -->`. Replace it in place; never add a second copy. If an older copy has the heading `## Codebase Atlas` but no markers, replace that section up to the next heading of the same level.

This block is what makes every future session read the atlas before the code, even when this skill is not loaded.

## Working on large repositories

- Measure first (file counts and rough size per top-level directory, after ignore rules), then plan.
- If you can start sub-agents (for example the Task tool), give each one a disjoint set of top-level directories, the page formats from `formats.md`, and the instruction to write only its own `modules/*.md` pages and to return its edges as rows. You then merge edges into `graph/edges.md` and write the cross-cutting pages yourself. No two workers write the same file.
- Without sub-agents, go module by module and write each page as soon as it is done, so progress survives an interrupted session. Record what is done in `CHANGELOG.md` under an "In progress" line and resume from there.
- Monorepo: one module page per package root, plus a package table in `INDEX.md`.

## When you finish

Tell the user in a few lines: how many modules, files, edges, tables and flows the atlas covers, what was skipped, and the top open questions. Do not paste the atlas into the chat.
