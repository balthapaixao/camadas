@AGENTS.md

## Claude-specific notes

- Skills: `.claude/skills/` is a generated mirror of `.agents/skills/`. Edit the canonical copy in `.agents/skills/`, then run `python3 scripts/handoff.py sync-skills`.
- Claude Project docs and Claude memory are invisible to the partner's tools. If you write something durable there, write it to the repo too (`handoff/` or `docs/`).
