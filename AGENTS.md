# AGENTS.md — Camadas

Instructions for **every** AI coding agent (Claude, Codex, Cursor, Copilot, Gemini, …) and every human working in this repo. Keep this file short; details live in `docs/`.

## 1. What this project is

Camadas is a GPS city guide that tells the stories of places in depth layers (0 Icons · 1 Known · 2 City · 3 Neighbourhood), being validated in **Lisbon and Barcelona**. Current phase: a single-file field prototype (`index.html`, GitHub Pages) plus a 2-week field test. The chosen differentiator is a **hybrid conversational guide grounded in verified local facts** — not AI narration, which is a commodity. Nights-and-weekends project; principle: **cheapest test for the biggest uncertainty before building more.**

People: **Balthazar** (owner, data engineer, Barcelona) and a **development partner**. Each uses different AI tools. Neither can see the other's chats, AI memories or Claude Project docs.

## 2. The one rule

**The repository is the only shared memory.** If it is not in the repo, the next person or agent does not know it. Anything decided, learned or left unfinished in a session must end up in `handoff/` or `docs/` before the session ends.

## 3. Start of every session (do this before changing anything)

1. Run `python3 scripts/handoff.py start` (or read the files below if you cannot run commands).
2. Read `handoff/STATUS.md` — current state, owners, next actions, open questions.
3. Read the **two latest** files in `handoff/checkpoints/` — what the last sessions did and what they left for you.
4. Skim `docs/DECISIONS.md` headings; read any entry related to your task. Do not contradict a decision silently — propose a new entry instead.
5. Tell your human, in their language, a 3-line summary of the state and what you plan to do. **If anything is ambiguous, ask before acting.**

## 4. During the session

- Work on a branch: `<author>/<short-topic>` (e.g. `balthazar/handoff-kit`, `partner/missed-stories`). **Never push to `main`.** `main` is what GitHub Pages serves.
- Small commits. Commit message: what and why. Add trailers:
  ```
  Agent: <tool and model, e.g. Claude Opus 5.5 | Codex | Cursor + GPT-5>
  Checkpoint: handoff/checkpoints/<file>.md
  ```
- Separate **[Measured]**, **[Fact]** (with a source link) and **[Hypothesis]** in docs. Do not invent numbers, competitors or sources; search and cite.
- Prototype changes: follow the skill `prototype-change` (CSV contract in `docs/EVENT-LOG.md`, bump `APP_VERSION`, test both simulated routes).
- City content (`memoria/*.md`): follow the skill `city-memory`.
- Secrets: never commit API keys, tokens, `.env`. The prototype must keep working with no keys.

## 5. End of every session (or before your context runs out, or before handing over)

Use the skill `session-checkpoint`. In short:

1. `python3 scripts/handoff.py checkpoint --author <you> --tool "<tool/model>" --slug <topic>` → fill every section of the new file. Checkpoints are **immutable** after merge; correct them with a new checkpoint.
2. Update `handoff/STATUS.md` (rewrite it; keep it to one page; update "Last updated").
3. If something was decided, append to `docs/DECISIONS.md` (never edit old entries).
4. `python3 scripts/handoff.py check` must pass.
5. Push the branch and open a PR. The PR description = the checkpoint's summary + "How to verify". The other human reviews and merges.

## 6. Languages

- Rules, docs, checkpoints, STATUS, commit messages, code comments: **English**.
- Talk to each human in their own language (Balthazar: Brazilian Portuguese, direct tone, no empty praise; be honest when something is weak).
- City content (`memoria/`), the live session script (`docs/field-test-plan.pt.md`) and the app UI: Portuguese — do not translate unless asked.

## 7. Map of the repo

| Path | What |
|---|---|
| `handoff/STATUS.md` | Current state (read first) |
| `handoff/checkpoints/` | One note per session, newest last by filename |
| `docs/DECISIONS.md` | Append-only decisions log (D1, D2, …) |
| `docs/ARCHITECTURE.md` | Repo layout, prototype, proposed product |
| `docs/BACKLOG.md` | Prioritised ideas |
| `docs/UX-REVIEW.md` | UX findings, the v2.2 fixes and the v3 redesign, verdicts on product UX decisions |
| `docs/EVENT-LOG.md` | CSV contract of the prototype |
| `docs/field-test-plan.pt.md` | 2-week field test, criteria to continue / pivot / archive |
| `index.html` | The prototype (no build step) |
| `memoria/` | City curiosity memory (sourced, reviewed by a human) |
| `osm/` | Static OSM cache — regenerate only with `scripts/osm_cache.py` |
| `scripts/handoff.py` | `start` · `checkpoint` · `check` · `sync-skills` |
| `scripts/sim_check.py` | Automated check of both simulated routes (Playwright) |
| `scripts/memory.py` | City memory pipeline in batches (collect, plan, sources, check, merge) |
| `audio/` | Pre-generated natural voice (Kokoro MP3) + manifests `audio/<city>.json`, `audio/ui.json` (scripts/tts.py) |
| `memoria/places/` | What the app speaks: `<city>.json` facts, `<city>.hooks.json` text, `batches/`, `sources/` |
| `.agents/skills/` | Canonical skills (mirrored to `.claude/skills/`, `.github/skills/`) |

## 8. Commands

```bash
python3 scripts/handoff.py start          # context bundle for a new session
python3 scripts/handoff.py checkpoint --author balthazar --tool "Claude Opus 5.5" --slug topic
python3 scripts/handoff.py check          # must pass before a PR
python3 scripts/handoff.py sync-skills    # after editing anything in .agents/skills/
python3 scripts/osm_cache.py              # regenerate OSM cache (needs internet; Overpass is flaky)
python3 analise/analisa.py dados/*.csv    # analyse field-test logs
python3 scripts/sim_check.py --shots shots # both simulated routes in headless Chrome (needs playwright)
python3 scripts/memory.py status           # city memory: collect · plan · sources · check · merge (skill memory-batch)
python3 scripts/tts.py lis --dry-run        # natural voice (Kokoro) audio for the memory; incremental (needs kokoro-onnx, ffmpeg)
```

There is no build. Verification = `python3 scripts/sim_check.py` (both simulated routes, light and dark, Wikipedia mocked) plus a look on a real phone over HTTPS (see skill `prototype-change`).

## 9. Skills

Skills are folders with a `SKILL.md` (open Agent Skills format). Canonical copies live in `.agents/skills/`; `sync-skills` mirrors them for tools that look elsewhere. If your tool does not load skills automatically, open the `SKILL.md` and follow it.

| Skill | Use when |
|---|---|
| `session-start` | Beginning any session in this repo |
| `session-checkpoint` | Ending a session, handing over, or context is about to run out |
| `prototype-change` | Changing `index.html` |
| `city-memory` | Adding, reviewing or verifying items in `memoria/` |
| `camadas-ui` | Any visual or interaction change to the app (brief, tokens, walking checklist); use with `frontend-design` |
| `frontend-design` | Generic design process (Anthropic, Apache 2.0, vendored unchanged) |
| `webapp-testing` | Playwright browser checks (Apache 2.0, vendored unchanged); used by `scripts/sim_check.py` |
| `memory-batch` | Writing one batch of the city memory (sources → English → pt/es → check → PR); many tools in parallel |
