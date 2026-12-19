# Contributing to codebase-atlas

Thank you for helping. This project exists for teams that cannot install tools, so every change is judged first by one rule:

> **The skill must stay pure Markdown and installable by copying files.** No scripts, binaries, packages, MCP servers, hooks that run code, or network calls inside `skills/codebase-atlas/`.

Ideas that need executable code are welcome as separate projects; feel free to link them in an issue.

## Ways to help

1. **Field reports** (most valuable). Run the skill on a real repository and report how it went with the *Field report* issue template: stack, rough size, agent and model, what the atlas got right and wrong, and how much reading it saved. Describe patterns rather than pasting proprietary code or schema.
2. **Unclear instructions.** If the agent had to guess, contradicted itself, or produced pages that do not match `references/formats.md`, open an *Unclear instruction* issue and quote the line.
3. **Pull requests** that make instructions clearer, cover a framework or schema source the skill misses, or shorten the files without losing meaning.

## Making a change

- Keep `SKILL.md` short. It is loaded every time the skill triggers; details belong in `references/`.
- Keep page formats in `references/formats.md` stable. If you must change a format, say how existing atlases should be migrated, and add an entry to `CHANGELOG.md`.
- Write instructions an agent can follow without guessing: concrete steps, concrete file names, explicit fallbacks when git or sub-agents are not available.
- Keep the safety rules intact: writes only under `docs/atlas/` and the marked block in `CLAUDE.md` / `AGENTS.md`; read-only metadata for databases; no row data, secrets or connection strings in the atlas.
- Test your change by copying the skill into [`examples/shop`](examples/shop) (into `.claude/skills/` or your agent's equivalent), deleting `examples/shop/docs/atlas`, and asking the agent to "map this repo, including the database". Check that the result still matches the formats and that the agent did not have to guess. If your change alters the output, regenerate the example atlas in the same pull request.
- Mention which agent and model you tested with in the pull request.

## Reporting a security concern

If you find an instruction that could make an agent leak data, write outside `docs/atlas/`, or run something it should not, please use GitHub's private vulnerability reporting (Security tab → *Report a vulnerability*) rather than a public issue.

## License

By contributing, you agree that your contributions are licensed under the MIT License of this repository.
