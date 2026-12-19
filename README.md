# codebase-atlas

**A code and database map for AI coding agents, installed by copying Markdown files.**

`codebase-atlas` is an Agent Skill (a `SKILL.md` folder, the format used by Claude Code, GitHub Copilot, Codex and others) that makes your coding agent read a repository and its database schema once, then write what it learned as plain Markdown under `docs/atlas/`: module maps, a dependency graph, an ER diagram, a data dictionary, which code reads and writes which table, and the main request flows. Every later session reads the atlas first and opens only the source files it points to, instead of scanning the repository again.

There is nothing to install. The skill is 7 Markdown files. No CLI, no package manager, no MCP server, no Docker, no network calls, no telemetry.

> Status: early release (v0.1.0). It has been tested end to end on the small example in [`examples/shop`](examples/shop), not yet on large production codebases. Field reports are the most useful contribution right now; see [Feedback](#feedback-and-contributing).

---

## Why this exists

Code-graph tools for AI agents work well, but almost all of them need something installed: a Python or Node package, a language-server binary, a local database, a vector store, an MCP server, or Docker. In many enterprises that is where it ends:

- Developer machines cannot install packages or run new executables without a security review.
- MCP servers and agent plugins count as new software with network and file access, and are blocked by policy.
- Package registries (PyPI, npm) are proxied or closed, and nothing may phone home.
- Approval for a new tool takes weeks, and has to be repeated for every update.

What these environments usually do allow is text: a `CLAUDE.md`, an `AGENTS.md`, a `.github/copilot-instructions.md`, a folder of Markdown skills. A reviewer can read a Markdown file in a few minutes and see exactly what it tells the agent to do.

`codebase-atlas` is built for that constraint. It moves the whole "build a graph of the codebase" idea into instructions the agent already knows how to follow with its built-in tools (read, list, search, write). The result is also Markdown, so it can be reviewed, diffed and committed like any other document.

### What you get, and what you give up

| | Install-based code-graph tools | codebase-atlas |
|---|---|---|
| Install | Package, binary, MCP server or Docker | Copy one folder of `.md` files |
| Security review | New executable code, dependencies, sometimes network access | Plain text you can read in minutes |
| How the map is built | Deterministic parsers (AST, tree-sitter, LSP) | The agent reads the code and writes the map |
| Precision | Exact for every call and import | Strong on structure and cross-module edges; may miss dynamic or reflective calls (these are listed as open questions) |
| First build | Fast, no model tokens | Costs model tokens once, in proportion to repo size |
| Database | Varies; often code only | Built in: schema from migrations, ORM models, DDL dumps or SQL in code |
| Output | Binary index or JSON, read through the tool | Markdown and Mermaid, readable by humans and by any agent |
| Staying current | File watchers, git hooks | A rule in `CLAUDE.md` / `AGENTS.md` makes the agent update the affected pages after each change |

If your environment lets you install a parser-based tool, that will be more precise. If it does not, this is a way to get most of the benefit with nothing to approve but text.

---

## What the atlas contains

```
docs/atlas/
├── INDEX.md              Entry point: purpose, stack, entry points, modules, stats, recorded commit
├── LOOKUP.md             "To do X, open Y" task table, symbol index, where settings are read
├── modules/<module>.md   One page per module: responsibility, files, key symbols, tables, edges
├── graph/edges.md        File/symbol dependency graph, one edge per row (imports, calls, http, events)
├── graph/modules.md      Module-level Mermaid diagram
├── db/schema.md          Data dictionary: tables, columns, types, keys, indexes, constraints
├── db/er.md              Mermaid ER diagrams per domain plus an overview
├── db/table-usage.md     Which code reads or writes each table, one row per (table, code)
├── flows/<flow>.md       Key request and job flows traced end to end, down to the tables
├── OPEN-QUESTIONS.md     What is unknown, inferred, skipped, or possibly unused
└── CHANGELOG.md          Which commit each build or update matches
```

Two of these files are deliberately line-oriented. `graph/edges.md` holds one edge per row and `db/table-usage.md` holds one (table, code) pair per row, so "who calls `createInvoice`?" or "what writes to `refunds`?" is a single text search, with no source file opened.

Every claim is marked `CONFIRMED` (seen in the code), `INFERRED` or `UNKNOWN`, and `OPEN-QUESTIONS.md` lists what was not explored. The atlas holds structure only: no data rows, secrets or connection strings.

See a complete generated atlas in [`examples/shop/docs/atlas`](examples/shop/docs/atlas/INDEX.md).

---

## Install

Copy the folder [`skills/codebase-atlas`](skills/codebase-atlas) (the `SKILL.md` file and the `references/` folder) to your agent's skills directory:

| Agent | For one repository | For all your repositories |
|---|---|---|
| Claude Code | `<repo>/.claude/skills/codebase-atlas/` | `~/.claude/skills/codebase-atlas/` |
| GitHub Copilot (agent mode) | `<repo>/.github/skills/codebase-atlas/` | `~/.copilot/skills/codebase-atlas/` |
| OpenAI Codex | `<repo>/.agents/skills/codebase-atlas/` | `~/.agents/skills/codebase-atlas/` |

Skill directories differ between agents and versions; check your agent's documentation if the skill is not picked up. You can download the repository as a ZIP from GitHub's **Code → Download ZIP** button and copy the folder by hand; no git client is required.

**Agents without skill support:** put the folder anywhere in the repository (for example `tools/codebase-atlas/`) and tell the agent: *"Read `tools/codebase-atlas/SKILL.md` and follow it to build the atlas for this repo."*

Start a new agent session after copying so the skill is picked up.

## Use

| You say | The agent does |
|---|---|
| "map this repo" / `/codebase-atlas` | **INIT**: builds the full atlas, then adds a short navigation rule block to `CLAUDE.md` and/or `AGENTS.md` |
| "update the atlas" | **UPDATE**: refreshes only the pages affected by recent changes |
| "map the database" | **DB**: runs only the database part |
| "is the atlas up to date?" | **CHECK**: reports drift and writes nothing |
| Any normal question: "who calls X?", "what writes table Y?", "what breaks if I change Z?" | **QUERY**: answers from the atlas, opens source only to confirm |

After the first build, the rule block in `CLAUDE.md` / `AGENTS.md` makes every later session read the atlas before the code and update the affected pages when it changes code, so you rarely need to call the skill again. The block is plain text between `<!-- codebase-atlas:start -->` and `<!-- codebase-atlas:end -->` markers; remove it to switch the behaviour off.

### Databases without installing anything

The skill reads the schema from what is already in the repository: Flyway, Liquibase, EF Core, Django, Rails, Alembic, Laravel, Prisma and golang-migrate migrations, ORM entities and models, `schema.sql` files and SQL strings in code.

If the live database has drifted from the migrations, export the DDL with the database client you already use (SSMS *Generate Scripts → schema only*, DBeaver, pgAdmin or SQL Developer *Generate DDL*) and drop the file into `docs/atlas/db/_source/`. The skill prefers that file. [`references/database.md`](skills/codebase-atlas/references/database.md) includes catalog queries for SQL Server, PostgreSQL, MySQL and Oracle that you can run yourself. The skill never connects to a database on its own. If a database tool is already available to the agent, it is limited to read-only metadata queries.

---

## Security and data handling

- **No code execution by the skill.** It contains no scripts. The agent uses only its built-in read, list, search and write tools. Git commands such as `git diff` are used only if your agent is already allowed to run them, and every step has a fallback without them.
- **No network access.** The skill fetches nothing and sends nothing anywhere beyond what your agent already does.
- **Writes are scoped.** It writes only under `docs/atlas/` and to the marked block in `CLAUDE.md` / `AGENTS.md`. It never changes application code while building or updating the atlas.
- **Schema, not data.** The atlas never contains table rows, credentials, connection strings or secret values from config files.
- **Reviewable.** All of the above is stated in [`SKILL.md`](skills/codebase-atlas/SKILL.md) and the reference files, which are short enough to review in one sitting.

The atlas describes your system's structure in detail. Treat `docs/atlas/` with the same confidentiality as the source code it describes.

---

## How it works

1. **INIT** follows [`references/init.md`](skills/codebase-atlas/references/init.md): applies ignore rules, reads manifests and READMEs, classifies the repository (API, frontend, worker, CLI, library, pipeline, monorepo), finds entry points, decides module boundaries, maps each module, then runs the database steps in [`references/database.md`](skills/codebase-atlas/references/database.md), traces a few key flows, and writes the lookup and index pages. On large repositories it splits the work by top-level directory across sub-agents when the host supports them, and writes each page as soon as it is done so that an interrupted session can resume.
2. **UPDATE** follows [`references/update.md`](skills/codebase-atlas/references/update.md): finds what changed (from `git diff` against the recorded commit, from the agent's own edits, or by comparing file listings), then edits only the affected rows and pages.
3. **QUERY** follows [`references/query.md`](skills/codebase-atlas/references/query.md): a fixed lookup route for each kind of question.

Page formats are fixed in [`references/formats.md`](skills/codebase-atlas/references/formats.md), so atlases look the same across repositories and agents can rely on their shape.

---

## Feedback and contributing

This project is shaped by how it works on real codebases, so the most valuable contribution right now is a field report: the language and framework, the rough size, which agent and model you used, what the atlas got right, what it got wrong, and whether it saved reading. Please open an issue using the **Field report** template. Do not paste proprietary code or schema into issues; describe the pattern instead.

Bug reports, unclear-instruction reports and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). The one hard rule for changes: **the skill must stay pure Markdown and installable by copying.** Proposals that add scripts, packages or servers belong in a separate project.

A Vietnamese guide is available in [docs/README.vi.md](docs/README.vi.md).

## License

[MIT](LICENSE). Copyright (c) 2026 ctphu, the owner of this repository.
