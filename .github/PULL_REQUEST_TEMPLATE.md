## What this changes

## Why

## Checklist
- [ ] `skills/codebase-atlas/` still contains only Markdown files, and installs by copying
- [ ] Safety rules unchanged (writes only under `docs/atlas/` and the marked block; no row data, secrets or connection strings; read-only database metadata)
- [ ] If page formats changed: `references/formats.md` updated, migration note and `CHANGELOG.md` entry added
- [ ] Tested on `examples/shop` (agent and model: ...), example atlas regenerated if the output changed
