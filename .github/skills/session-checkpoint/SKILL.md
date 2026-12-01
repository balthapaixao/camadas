---
name: session-checkpoint
description: Write the handover checkpoint, update STATUS and decisions, run the check and open a PR at the end of a Camadas work session. Use when finishing work, handing over to the other person, switching tools, or when your context window is about to run out.
---

# Session checkpoint

A checkpoint is what the next person's agent will read instead of your chat. Write it for someone who knows the project but saw nothing of this session.

## Steps

1. Commit your work on your branch (`<author>/<topic>`).
2. Create the checkpoint file:
   ```bash
   python3 scripts/handoff.py checkpoint --author <balthazar|partner-handle> --tool "<tool and model>" --slug <short-topic> [--title "Human readable title"]
   ```
   It pre-fills date (UTC), branch, base/head commits, commit list and changed files.
3. Fill **every** section; remove every `<!-- fill … -->` marker:
   - **Goal** — what the human asked, in one or two lines.
   - **Done** — only finished things, with paths.
   - **Decisions** — ids of new `docs/DECISIONS.md` entries, labelled with who decided (human vs agent suggestion).
   - **State after this session** — what is on `main`/Pages vs only on the branch; what is broken or half-done.
   - **Next steps** — ordered, each with an owner.
   - **Open questions** — who must answer.
   - **How to verify** — exact commands/clicks.
   - **Notes for the next agent** — gotchas, intentional oddities, failed attempts.
   Keep it to about one screen. Separate [Measured] / [Fact] (with link) / [Hypothesis].
4. Rewrite `handoff/STATUS.md` (one page): update "Last updated", the branches table, next actions, open questions.
5. If anything was decided, append a new entry to `docs/DECISIONS.md` (never edit old ones; use "Supersedes Dn").
6. If you edited `.agents/skills/`, run `python3 scripts/handoff.py sync-skills`.
7. Run `python3 scripts/handoff.py check` and fix everything it reports.
8. Commit with trailers:
   ```
   Agent: <tool and model>
   Checkpoint: handoff/checkpoints/<file>.md
   ```
9. Push and open a PR to `main` using `.github/pull_request_template.md`. Do not merge your own PR unless the human explicitly says so.

## If you are about to run out of context
Do steps 2–4 immediately with what you have, mark unfinished work clearly under "State after this session", commit, push. A partial checkpoint is far better than none.
