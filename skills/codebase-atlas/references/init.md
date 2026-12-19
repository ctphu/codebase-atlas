# INIT: build the atlas from scratch

Follow the steps in order. Write each page as soon as it is ready instead of holding everything until the end. Page formats are in `formats.md`; the database part is in `database.md`.

## Step 0. Ignore rules

Merge, in this order:

1. Built-in ignores: `.git/`, `node_modules/`, `vendor/`, `bower_components/`, virtualenvs (`.venv/`, `venv/`, `env/`), build output (`dist/`, `build/`, `out/`, `target/`, `bin/`, `obj/`, `.next/`, `.nuxt/`), caches (`__pycache__/`, `.cache/`, `.gradle/`, `.idea/`, `.vscode/`), coverage, logs, lockfiles, minified files (`*.min.js`, `*.min.css`), source maps, binaries, images, fonts, archives.
2. The project's `.gitignore`.
3. Anything the user asks to skip.

Generated code (protobuf, OpenAPI clients, ORM-generated files) is mapped only if navigation needs it, and marked `Generated, do not edit by hand`.

## Step 1. Reconnaissance (cheap reads only)

Read, in this order, and stop as soon as you understand what the system is:

- Root `README*`, `CONTRIBUTING*`, existing `CLAUDE.md` / `AGENTS.md`, `docs/` index pages.
- Build and dependency manifests: `package.json`, `pnpm-workspace.yaml`, `pom.xml`, `build.gradle*`, `settings.gradle*`, `*.csproj`, `*.sln`, `go.mod`, `Cargo.toml`, `pyproject.toml`, `requirements*.txt`, `composer.json`, `Gemfile`.
- Runtime and deploy config: `Dockerfile`, `docker-compose*`, `*.yaml` under `k8s/`, `helm/`, `.github/workflows/`, `.gitlab-ci.yml`, `appsettings*.json`, `application*.yml|properties`, `.env.example` (never copy secret values).
- The directory tree, two to three levels deep, with file counts per directory.

Record: purpose (one or two sentences), languages and frameworks, how it runs (web API, frontend, CLI, worker, library, pipeline, monorepo), the database engine(s), and external services.

## Step 2. Classify the archetype

| Archetype | Tracing strategy for flows |
|---|---|
| Backend API / service | Request → route/controller → service → repository/DAO → table, and the response path back |
| Frontend app | Route → page/component → state/store → API call → back to render |
| Full-stack | Both of the above joined at the API boundary |
| Worker / job / consumer | Trigger (schedule, queue message) → handler → side effects (tables, queues, files) |
| CLI | Argument parsing → command handler → effects |
| Library | Public API surface → internal modules; no flows, document the public entry points instead |
| Data pipeline / ETL | One record through every stage, with the table or file at each stage |
| Infrastructure as code | Resource graph: modules → resources → outputs |

## Step 3. Find entry points

Look for `main` functions, `Program.cs`, `Application.java` with `@SpringBootApplication`, `manage.py`, `app.py`, `server.*`, `index.*` at the source root, route registrations (controllers, `@RestController`, `@app.route`, `router.get`, `MapGet`), scheduled jobs (`@Scheduled`, cron definitions), queue consumers, CLI command definitions, and exported package entry points. List them in `INDEX.md` with path + symbol.

## Step 4. Decide the module boundaries

A module is the unit a developer would name when describing the system ("auth", "billing", "orders API", "shared utils"). Usually it is a top-level source directory or package. Rules of thumb:

- Prefer the project's own structure (packages, namespaces, workspace packages, bounded contexts).
- A directory with more than about 40 source files or 6,000 lines gets split into child module pages (`modules/billing.md`, `modules/billing.refunds.md`).
- Small leftover directories can share one page (`modules/misc.md`).
- A lone source file at the source root that wires the app together (`app.py`, `main.go`, `Program.cs`) gets its own small page, usually `modules/app.md`.
- Schema sources (`migrations/`, `db/migrate/`, `schema.sql`, Liquibase changelogs, database projects) get no module page. They are covered by `db/`. Count them as "schema files" in the stats, not as mapped source files.
- If the code is organised by layer (api, services, repo) rather than by business domain, keep the layer modules, and also name the business domains (orders, billing...) in `INDEX.md`. Use those domains for grouping tables and for `LOOKUP.md` tasks.

Write the module list into `INDEX.md` before mapping, so an interrupted session knows the plan.

## Step 5. Map each module

For each module, read its files (skim, do not study): exports, public classes and functions, what it imports, what imports it, which tables or external services it touches. Then write `modules/<module>.md` in the format from `formats.md`, and append its rows to `graph/edges.md`:

- `imports`: file A imports/requires/uses file or package B.
- `calls`: symbol A calls symbol B (record the important calls between modules, not every internal call).
- `implements` / `extends`: class relations across modules.
- `http`: frontend or service A calls endpoint B (match the route string to its handler when you can).
- `publishes` / `consumes`: queue or event topics.
- `reads` / `writes`: table access goes to `db/table-usage.md`, not to `edges.md`.

Edges inside one small file are not worth recording. Focus on edges that cross files and, above all, modules.

For files over 1000 lines, add the section map described in `formats.md` to the module page.

## Step 6. Database

Run `database.md` now. It fills `db/schema.md`, `db/er.md` and `db/table-usage.md`. Table usage needs the module mapping from step 5, which is why it comes after.

## Step 7. Module graph

From `graph/edges.md`, collapse edges to module level and write `graph/modules.md`: a Mermaid `flowchart` of modules (at most about 25 nodes; group the rest) and a module edge table with edge counts. Mark modules nothing depends on (likely entry points or dead code) and modules everything depends on (foundational).

## Step 8. Flows

Pick up to 3 to 6 representative flows (fewer if the system has fewer) using the archetype strategy from step 2 (the main user action, the main write path, one background job, one integration). Trace each through real code to the tables it touches and write `flows/<flow>.md`. Include the failure branches you actually see in the code. Stop the trace where evidence ends (external service, dynamic dispatch) and say so.

## Step 9. Lookup page

Write `LOOKUP.md`:

- **Task table**: about 15 to 40 rows of "To do X → open these files (path + symbol) → also check these". Draw rows from routes, flows, configuration and the domains you mapped. This is the page that saves the most reading, so make the tasks concrete ("add a field to the order API", "change the refund rule", "add a new report").
- **Symbol index**: the public or widely used symbols, one per row, symbol → file → module. Roughly 50 to 300 for a medium or large repo.

All counts in this skill (task rows, symbols, flows) are guides for medium and large repositories. In a small repository write only what is real: fewer rows and fewer flows are fine. Never pad.
- **Config and environment**: where each important setting is read.

## Step 10. Index, questions, changelog, protocol

1. Finish `INDEX.md`: purpose, stack, archetype, entry points, module table with one-line responsibilities and links, database summary, stats (modules, files mapped, edges, tables, flows), the recorded commit (from `git rev-parse HEAD` if a shell is allowed; otherwise the date and "commit unknown"), and the navigation order.
2. Write `OPEN-QUESTIONS.md`: skipped areas, unresolved dynamic calls, tables with no code that uses them, code that seems unused, INFERRED claims worth confirming.
3. Add the first entry to `CHANGELOG.md`.
4. Install the protocol block from `claude-md-block.md` into `CLAUDE.md` and/or `AGENTS.md`.
5. Ask the user whether `docs/atlas/` should be committed (shared with the team and future sessions, recommended) or added to `.gitignore` (personal only). Do not decide for them.

## Self-check before reporting

- Every module listed in `INDEX.md` has a page, and every page is linked from `INDEX.md`.
- Every path in the atlas exists (spot-check at least 20 with a file search).
- Every table in `db/schema.md` appears in `db/er.md`, and every row in `db/table-usage.md` names a real file.
- `graph/edges.md` and `db/table-usage.md` have exactly one fact per row.
- No secrets, connection strings or row data anywhere under `docs/atlas/`.
