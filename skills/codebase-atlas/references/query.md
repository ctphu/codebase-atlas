# QUERY: answer from the atlas

The atlas exists so that questions cost a few small reads instead of a scan of the source. Follow the route for the question type, and stop as soon as you can answer.

## Routes

| Question | Read, in order |
|---|---|
| "Where is X?" / "Which file does Y?" | `LOOKUP.md` (tasks, then symbols) → the module page |
| "How does feature Z work?" | `LOOKUP.md` task row → `flows/` page if one fits → module pages on the path |
| "Who calls / uses X?" | Search `graph/edges.md` for X (the symbol name or the file path). Rows with X in the To column are the callers. |
| "What does X depend on?" | Search `graph/edges.md` for rows with X in the From column |
| "What breaks if I change X?" | Callers of X from `edges.md`, then their callers (stop at 2 hops unless asked), plus tables X writes from `db/table-usage.md`, plus flows that pass through X |
| "Which tables does this call path / feature read or write?" | Start at the entry symbol. Follow `calls` rows in `graph/edges.md` downward (From = current symbol) until you reach data-layer symbols, then look each one up in `db/table-usage.md`. If a `flows/` page covers the path, its Data touched table already has the answer. |
| "What is in table T?" / "What does column C mean?" | `db/schema.md` (or `db/domains/<domain>.md`) |
| "How are tables related?" | `db/er.md` |
| "Which code reads or writes table T?" | Search `db/table-usage.md` for T |
| "Where is setting S used?" | `LOOKUP.md` configuration section |
| "Overall architecture?" | `INDEX.md` → `graph/modules.md` |

Search means the agent's text search over the atlas files, for example searching `docs/atlas/graph/edges.md` for `createInvoice`. One search over a line-per-fact file is the whole point of that format.

## Confirming before acting

- For an explanation, the atlas is enough. Say which atlas pages you used, and pass on any INFERRED or UNKNOWN label.
- Before editing code, open the specific source files the atlas pointed to and confirm the symbols are still there. If the atlas was wrong (missing file, renamed symbol, wrong table), fix those rows as part of the task and note it in `CHANGELOG.md`.
- If the atlas has no answer, search the source narrowly (the module the atlas suggests first), answer, and then add what you learned to the atlas (a LOOKUP row, a missing edge) so the next session does not search again.

## When the atlas looks stale

If paths it names are missing, or `INDEX.md` is far behind the code, tell the user and offer an UPDATE (or run it if the protocol block says to keep the atlas current). Do not silently answer from a stale atlas.
