---
date_utc: 2026-12-01 18:16
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/design-skills-ux-review
base_commit: 82cff34
head_commit: 82cff34
---

# Design skills and UX review (v2.2)

## Goal
Balthazar: "adicione essas skills para o design e reavalie as decisoes de uiux" — ten design skills listed (eight from `/mnt/skills`, two from his `praca-skills` plugin).

## Done
- Vendored `frontend-design` (Anthropic, Apache 2.0, unchanged, with `LICENSE.txt`) into `.agents/skills/frontend-design/`.
- New skill `.agents/skills/camadas-ui/SKILL.md`: Camadas design brief (walking, one hand, sun, audio-first), hard constraints, AI-default traits to remove, proposed redesign direction (depth gauge, ordinal colour ramp, Atkinson Hyperlegible Next), PR checklist.
- `sync-skills` run: both skills mirrored to `.claude/skills/` and `.github/skills/`.
- `docs/UX-REVIEW.md`: measured findings F1–F6 on v2.1, what v2.2 changes, verdicts on every product UX decision (hybrid guide, Lore ideas), table of all ten skills with the reason each was or was not added.
- `index.html` v2.2 (`APP_VERSION = "v2.2-2026-12-01"`): reaction buttons always visible (2 × 2 grid, only the story text scrolls), 44 px buttons in the bottom sheet, badge text colour chosen by contrast (`onColor()`), text box resets to top on each story. CSV contract untouched.
- `AGENTS.md` (skills table, repo map), `docs/ARCHITECTURE.md` (v2.2 line, pointer to the re-evaluation).

## Decisions
- D17 — which design skills live in the repo and why (`frontend-design` vendored, `camadas-ui` new, the rest not).
- D18 — v2.2 fixes only what biases the test or fails accessibility; visual redesign waits for the test result (after 2026-12-14).
- Made by Claude without asking (the session resumed after a context reset with the instruction to continue without questions); Balthazar approves or rejects them in the PR.

## State after this session
- On this branch only; Pages still serves v2.1 until the PR is merged.
- [Measured] v2.2 from this branch (raw.githack preview, 375 × 812, sound replaced by a 1.5 s timer):
  - Lisbon: `APP_VERSION` v2.2-2026-12-01; OSM `via=cache` (514 ms), Wikipedia live (2.6 s); 1 narrated / 1 finished; reaction buttons at y = 706–802 px (v2.1: 885–969 px, below the fold).
  - Barcelona: OSM cache (317 ms), Wikipedia live (2.4 s); 6 narrated / 6 finished; 0 fetch errors; layer counts 4 / 13 / 68 / 149; buttons at y = 706–802 px.
  - Badge text dark on light layer colours (dark scheme, layer 0), white on dark ones; CSV keys still start with the 12 v1 columns.
- Not done: the redesign itself (proposal only), `webapp-testing` skill (suggested, needs OK), Claude Project mirror of the new docs.

## Next steps
1. Review and merge this PR before the Barcelona calibration on 2026-12-05, so both cities run v2.2 (balthazar).
2. After merge: run both simulated routes on Pages on a phone, light and dark; then tag `teste-bcn` as planned (balthazar, 2026-12-05).
3. During the Wizard-of-Oz sessions, note how often participants look at the phone — it decides the "suggested questions on screen" verdict in `docs/UX-REVIEW.md` §4 (balthazar).
4. After 2026-12-14, only if the test says continue: 1-day mock of the redesign following `camadas-ui` (any agent).

## Open questions
- Add praça's `webapp-testing` (Playwright) to automate the two simulated routes? (balthazar)
- OK to ship v2.2 to the test, or keep v2.1 frozen as is? Default in this PR: ship v2.2. (balthazar)

## How to verify
- `python3 scripts/handoff.py check` passes.
- Branch preview (no merge needed): open https://raw.githack.com/balthapaixao/camadas/balthazar/design-skills-ux-review/index.html on a phone or a 375 × 812 viewport, pick "Lisboa · simulação", press "Começar passeio": the four reaction buttons are visible without scrolling while the long Praça do Comércio text plays; the text scrolls inside its box. Repeat with Barcelona.
- Settings → layer 1 story in light mode: badge text is dark, not white.
- Export CSV from "Registro": header still starts `t,tester,mode,lang,type,key,title,layer,src,views,lat,lon`; `app` column says `v2.2-2026-12-01`.

## Notes for the next agent
- `.now` is now `display:flex`; the `.now[hidden]{display:none}` rule is required or the card shows before the first story.
- `onColor()` reads hex from CSS variables; if a layer colour is ever written as `rgb()`/`hsl()` it will default to dark text.
- The `frontend-design` copy must stay byte-identical to upstream (licence); put Camadas-specific guidance in `camadas-ui`.
- If the colour scheme switches while a story is shown, the badge keeps the previous scheme's colours until the next story (inline style). Harmless; noted.
- taste-skill was deliberately not vendored: no licence file, 40 MB, and an auto-running Stop hook.

## Commits in this session
- (see the PR; base `82cff34`)

## Files changed
- A .agents/skills/frontend-design/{SKILL.md,LICENSE.txt} (+ mirrors in .claude/, .github/)
- A .agents/skills/camadas-ui/SKILL.md (+ mirrors)
- A docs/UX-REVIEW.md
- M index.html, AGENTS.md, docs/ARCHITECTURE.md, docs/DECISIONS.md, handoff/STATUS.md
