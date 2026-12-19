# UPDATE: keep the atlas in step with the code

Update only what the change touched. Never rebuild the whole atlas unless more than about a third of the modules changed or the user asks for it.

## Step 1. Find what changed

Use the first method available:

1. **Git through a shell, if allowed.** Read `commit:` from `docs/atlas/INDEX.md`, then:
   - `git diff --name-status <recorded-commit>..HEAD` for committed changes,
   - `git status --porcelain` for uncommitted ones.
   If the recorded commit is not in history (rebased, squashed), fall back to method 3.
2. **The change you just made.** If you edited code in this session, you already know the files. Use that list.
3. **No shell.** Ask the user which files or features changed, or list files under the source roots and compare against the files named in module pages: new files are those no page lists, removed files are those pages list that no longer exist. In Claude Code the file-search tool returns files newest first, so the first results show recently modified files; check those against the `updated:` dates of their module pages.

Filter the list through the ignore rules from `init.md`, and drop `docs/atlas/`, `CLAUDE.md` and `AGENTS.md` themselves: changes to the atlas are not code changes.

Pages keep their own `commit:` values. After an UPDATE, untouched pages still show the older commit they were last checked against; that is intended and tells a reader which pages were re-verified. `INDEX.md` always carries the commit the atlas as a whole matches.

## Step 2. Decide what to update

| Change | Update |
|---|---|
| File added, removed, moved or renamed | Its module page (Files table), `graph/edges.md` rows for it, `LOOKUP.md` rows naming it, parent module links |
| Public symbol added, removed or its signature changed | Module page (Key symbols, Public surface), `LOOKUP.md` symbols, edges that name it |
| New or changed import / call across modules | `graph/edges.md`, then recount `graph/modules.md` |
| Route, queue topic or event added or changed | `graph/edges.md` (http, handled-by, publishes, consumes), affected flows |
| Migration, schema file, entity/model, or dump in `db/_source/` changed | Run the affected parts of `database.md`: `db/schema.md`, `db/er.md`, and `db/table-usage.md` if queries changed |
| Raw SQL or repository method changed | `db/table-usage.md` rows for that file (direct and via rows) |
| New status/enum value, constant or lookup value that `db/schema.md` lists for a column | The values list for that column in `db/schema.md` |
| File over 1000 lines changed | Its section map |
| Internal implementation only, no change to symbols, imports, tables or routes | Nothing, except a flow page if the flow's steps changed |
| New directory that forms a new module | New module page, `INDEX.md` module table, `graph/modules.md` |

## Step 3. Apply

- Edit only the affected rows and sections. Do not rewrite whole pages.
- In `graph/edges.md` and `db/table-usage.md`, replace the block of rows for each changed file: delete all rows whose From (or File) is that file, then add the new rows in sorted position.
- Re-check any `INFERRED` claim the change might confirm or break.
- Bump `updated:` and `commit:` in the front block of each page you edited.

## Step 4. Close

1. Update `INDEX.md`: stats, `commit:` (from `git rev-parse --short HEAD` when available), `updated:`.
2. Add a `CHANGELOG.md` entry: date, commit, the files that changed, the atlas pages updated.
3. Report in one or two lines which pages you updated and anything left as an open question.

## Staleness check (CHECK mode, writes nothing)

1. Compare the recorded commit to HEAD (git), or the newest source files to the page dates (no shell).
2. Spot-check 20 paths and 20 symbols named in the atlas: do they still exist?
3. Spot-check 5 tables and their key columns against the newest schema source.
4. Report: how far behind the atlas is, what is broken (missing paths, renamed symbols, new tables), and whether an UPDATE or a full INIT is the cheaper fix.

## When to update without being asked

The protocol block in `CLAUDE.md` / `AGENTS.md` tells the agent to run UPDATE at the end of any task that changed code in a way the table above lists. That keeps the atlas fresh with almost no extra cost, because the agent already knows what it changed.
