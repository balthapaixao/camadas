---
date_utc: 2026-12-03 17:51
author: balthazar
tool: Claude Opus 5.5 (claude.ai)
branch: balthazar/ux-study
base_commit: ea6732b
head_commit: a4e9cb0
---

# UX study

## Goal
Balthazar (2026-12-03, in Portuguese): check the current state, look for UX improvements, look at reference sites, think about next steps and document everything; only what is really good, no small improvements; extra focus on interactivity and attention-grabbing design "like Apple: simple, comfortable, very useful". Answered: study and document only (no prototype code); deliver as branch + PR and in the Claude Project docs; he is away and reachable by phone only.

## Done
- `docs/UX-STUDY-2026-12.md`: method, measured findings (content parity between the cities, pacing, screen lock, "Conta mais" needs eyes), proposals P1–P10 with sources, strategy (native shell, grounded conversation, residents), priority table, open questions.
- `docs/ux/ux-study-2026-12.svg`: sketches of P5 (welcome), P6/P7 (walking: progress ring, "A seguir", quieter map) and P9 (walk summary). Rendered and checked with `rsvg-convert`.
- `docs/BACKLOG.md`: new section "Proposed by the UX study" with items 18–25 (next free number now 26).
- `docs/UX-REVIEW.md` §10: pointer to the study.
- Live app (v3.8) audited in the Claude desktop built-in browser at 375 × 812; content of `memoria/places/` measured with Python; queue simulated with a simple model of `check()`/`next()`.

## Decisions
None. Everything in the study is a proposal for Balthazar.

## State after this session
Docs only, on branch `balthazar/ux-study` (PR). `main` / Pages unchanged (v3.8).

## Next steps
1. balthazar: read `docs/UX-STUDY-2026-12.md` §0 and §6 and answer the four open questions; merge the PR.
2. any agent, if Balthazar agrees: P1, rewrite batches for the Barcelona **session route** (Pl. Catalunya → Born; ~92 places within 60 m), then `tts.py bcn --style 2` on the Mac.
3. any agent, if Balthazar agrees: P2 pacing rule + P3 `dwell` logging in `index.html` (skill `prototype-change`; new APP_VERSION; CSV v1 columns unchanged; `sim_check.py`).
4. any agent: P5 welcome screen before the Lisbon tester walks, if Balthazar wants it.

## Open questions
- P1 and P2 before the Barcelona participant sessions, or keep the sessions as they are? (balthazar)
- Pacing: ~20 s of quiet between stories, or a dense guide in the Gòtic? (balthazar)
- Native shell only if the test says continue, or earlier for the daily walk? (balthazar)
- Which of P3, P5, P9 before the Lisbon tester? (balthazar)

## How to verify
```
python3 scripts/handoff.py check
rsvg-convert -w 1260 docs/ux/ux-study-2026-12.svg -o /tmp/mock.png   # look at the sketches
```
Re-measure the content-parity numbers (§2.1): count places within 60 m of `CITIES.bcn.route` / `CITIES.lis.route` in `memoria/places/<city>.json` that have text in `<city>.hooks.json`, how many have `"style": 2`, how many `pt.hook` end with "?". Expected on `ea6732b`: lis 16/16/0, bcn 92/0/89.
Open each link in the study; every [Fact] has one.

## Notes for the next agent
- The pacing numbers (§2.2) come from a simplified model written in this session (no "Conta mais", constant 1.4 m/s, 14.5 characters/s), not from the app. Use them to compare cities, not as absolute numbers. A real check: run "Simular Barcelona" with logging and count `narrated` vs `missed` per layer.
- Copy in the SVG follows the `camadas-ui` rules (no caps, no middle dots).
- The Ajustes overflow (22 px at 375 px) is noted in §5 as a small fix, not done.

## Commits in this session
- `a4e9cb0` docs: UX study 2026-12-03 (references, measured findings, proposals P1-P10, sketches); backlog 18-25

## Files changed
- M	docs/BACKLOG.md
- M	docs/UX-REVIEW.md
- A	docs/UX-STUDY-2026-12.md
- A	docs/ux/ux-study-2026-12.svg
