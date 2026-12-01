---
date_utc: 2026-12-01 18:00
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/handoff-kit
base_commit: b6704e3
head_commit: 8d95d70
---

# Lisbon memory, OSM cache deploy, AI-agnostic handoff kit

## Goal
Balthazar (in Portuguese): "bcn verified, create Lisbon and deploy" and "prepare the project architecture with checkpoints so that the other agents and AIs of my development partner also read and know what was passed from my session to his and from his to mine; make the rules AI-agnostic (Cursor, Claude, Codex, etc.); add skills and tools if needed; ask me if in doubt".

This is the **first checkpoint** of the repo. Earlier work on 2026-12-01 (prototype v2/v2.1, field-test plan, concept) is summarised in `docs/DECISIONS.md` D1–D14.

## Done
- **On `main` (deployed, commit `b6704e3`, before the branch rule existed):** `osm/lis.json` + `osm/bcn.json` (OSM cache generated on Balthazar's Mac), `memoria/bcn.md` v1 (20 items reviewed by Balthazar), `memoria/lis.md` v0 (20 sourced items, draft).
- **On this branch:** `AGENTS.md` (rules for all agents), `CLAUDE.md` (imports AGENTS.md), `.gemini/settings.json`, `.github/copilot-instructions.md`, `.github/pull_request_template.md`. A read-only PR check workflow is staged at `scripts/ci/handoff-check.yml`: pushing to `.github/workflows/` was refused because the agent's GitHub token lacks the `workflow` scope.
- `handoff/STATUS.md`, `handoff/checkpoints/{README,TEMPLATE}.md`, this checkpoint.
- Skills in `.agents/skills/`: `session-start`, `session-checkpoint`, `prototype-change`, `city-memory`; mirrored to `.claude/skills/` and `.github/skills/`.
- `scripts/handoff.py` with `start`, `checkpoint`, `check`, `sync-skills`.
- Docs translated to English and moved: `docs/DECISIONS.md` (D1–D14 translated, D15–D16 new), `docs/ARCHITECTURE.md` (now also covers repo layout), `docs/BACKLOG.md`; new `docs/EVENT-LOG.md`; `PLANO-TESTE.md` → `docs/field-test-plan.pt.md` (still Portuguese, English summary on top).

## Decisions
- D15 — Barcelona memory verified; Lisbon draft; OSM cache deployed (facts).
- D16 — Repo is the single source of truth; shared docs in **English** (Balthazar's choice); **branch + PR** (Balthazar's choice); partner not yet a collaborator (Balthazar's answer). Tool list (Cursor, Claude, Codex, Copilot/Gemini) from Balthazar.

## State after this session
- Live on Pages: app v2.1 + OSM cache + memories (from `main`). At the time of writing, Pages had not yet served `osm/lis.json` (build in progress); the app falls back to live Overpass meanwhile.
- Handoff kit exists **only on this branch** until the PR is merged.
- `python3 scripts/handoff.py check` passes on this branch.
- Not done: the partner is not a GitHub collaborator yet; nobody has tested the kit from Cursor/Codex/Copilot.

## Next steps
1. Balthazar: review and merge this PR; add the partner as collaborator (GitHub → Settings → Collaborators); enable the PR check from your Mac: `git mv scripts/ci/handoff-check.yml .github/workflows/` (delete its first two comment lines), commit, push on a branch, PR.
2. Partner: clone, run `python3 scripts/handoff.py start`, confirm their tools pick up `AGENTS.md` (Cursor/Codex/Copilot natively; Gemini via `.gemini/settings.json`), then write a short checkpoint on a branch `<handle>/hello` saying which tools/models they use. 
3. Balthazar: field-test prep per `handoff/STATUS.md` (recruiting, Barcelona calibration on 2026-12-05).
4. Any agent: when the Pages build finishes, confirm the app logs `fetch_via=cache` in both simulated routes (see How to verify).

## Open questions
- Partner's GitHub handle (for branch names / checkpoint author)? — Balthazar.
- Does the partner prefer squash-merge or merge commits? (affects how commit trailers survive) — Balthazar + partner.
- Should the partner also get access to the Claude Project "Camadas"? Not required by the kit. — Balthazar.

## How to verify
```bash
git checkout balthazar/handoff-kit
python3 scripts/handoff.py start        # prints STATUS, this checkpoint, decisions
python3 scripts/handoff.py check        # must print OK
# negative test: swap two v1 keys in logEvent() of index.html -> check must FAIL; then revert
```
After merge: open https://balthapaixao.github.io/camadas/, pick "Lisboa · simulação", Start; in Registro the `fetch` rows for osm should have `fetch_via=cache`.

## Notes for the next agent
- `.claude/skills/` and `.github/skills/` are **generated copies**; edit `.agents/skills/` and run `sync-skills` (copies, not symlinks, so it works on Windows).
- `check` parses the `const e={...}` object in `logEvent()` to guard the CSV contract; if you refactor that function, keep a literal object or update `object_keys()` in `scripts/handoff.py`.
- The commit on `main` (`b6704e3`) predates the branch rule; from now on nothing goes to `main` without a PR.
- An earlier attempt to add a *scheduled* GitHub Action that auto-commits the OSM cache was rejected (D5). The PR-check workflow in `scripts/ci/` only reads; it is not active until a human moves it to `.github/workflows/`.
- Claude Project docs (`claude/*.md` in Balthazar's Claude Project) mirror some of these docs for Balthazar's convenience; the repo is authoritative.

## Commits in this session
- `8d95d70` Add AI-agnostic handoff kit: AGENTS.md, STATUS, checkpoints, skills, handoff.py, English docs
- (next) Add first checkpoint and STATUS for the handoff-kit session

## Files changed
- A	.agents/skills/city-memory/SKILL.md
- A	.agents/skills/prototype-change/SKILL.md
- A	.agents/skills/session-checkpoint/SKILL.md
- A	.agents/skills/session-start/SKILL.md
- A	.claude/skills/city-memory/SKILL.md
- A	.claude/skills/prototype-change/SKILL.md
- A	.claude/skills/session-checkpoint/SKILL.md
- A	.claude/skills/session-start/SKILL.md
- A	.gemini/settings.json
- A	.github/copilot-instructions.md
- A	.github/pull_request_template.md
- A	.github/skills/city-memory/SKILL.md
- A	.github/skills/prototype-change/SKILL.md
- A	.github/skills/session-checkpoint/SKILL.md
- A	.github/skills/session-start/SKILL.md
- A	AGENTS.md
- D	ARQUITETURA.md
- D	BACKLOG.md
- A	CLAUDE.md
- D	DECISOES.md
- M	README.md
- M	analise/analisa.py
- A	docs/ARCHITECTURE.md
- A	docs/BACKLOG.md
- A	docs/DECISIONS.md
- A	docs/EVENT-LOG.md
- R096	PLANO-TESTE.md	docs/field-test-plan.pt.md
- A	handoff/STATUS.md
- A	handoff/checkpoints/README.md
- A	handoff/checkpoints/TEMPLATE.md
- M	index.html
- A	scripts/ci/handoff-check.yml
- A	scripts/handoff.py
