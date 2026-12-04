---
date_utc: 2026-12-03 19:26
author: balthazar
tool: Claude Opus 5.5 (claude.ai)
branch: balthazar/pacing-onboarding-summary
base_commit: 84bd75a
head_commit: a2d4341
---

# v3.9: pacing, dwell, welcome, summary

## Goal
Balthazar answered the four questions of the UX study (2026-12-03, by phone): "1 - sim / 2 - 20 segundos de silencio / 3 - continua / 4 - pode ser os tres". So: P1 + P2 before the Barcelona sessions, 20 s of quiet, native shell only if the test says continue, and P3 (dwell log), P5 (welcome) and P9 (summary) before the Lisbon tester. This PR is P2, P3, P5, P9; P1 (memory rewrite) is a separate PR.

## Done
- `index.html` v3.9: `GAP_MS` 20 s of quiet after a story ends by itself (simulation: ÷ speed); "Pular"/"Não curti" still go straight on. `pickNext()`: least-played layer in this session first, ties by distance (no more icons first). `checkDwell()` logs `dwell` (still ≥ 8 s within 6 m, ≤ 40 m from the story, during it or ≤ 30 s after). Welcome dialog (first open; "Começar passeio" = `start()`; "Ver o mapa antes"; Ajustes › Como funciona). "Ver seu passeio" button when paused → summary dialog (time, km, mini route with heard stories, per-layer bars, deepest story, missed, Share). Walked route drawn faintly on the map. Ajustes fits 375 px. New I18N keys in pt/en/es.
- CSV: v1 columns unchanged; new events `dwell`, `welcome`, `summary`; new extras `gap_s` (start), `queue_n` (auto narrated). `docs/EVENT-LOG.md` v3.9 notes.
- `scripts/sim_check.py`: welcome once, pickNext, dwell, summary, no auto story inside the gap, settings width.
- `analise/analisa.py`: columns "parou_perto" (dwell ÷ narrated) and "perdidas" per layer; dwell/missed do not disturb the hook-completion logic.
- `docs/DECISIONS.md` D34, D35; `docs/BACKLOG.md` 18–21 marked done; `docs/field-test-plan.pt.md` (version line, show the summary only after free recall, new metrics); `docs/guia-lisboa.pt.md` (welcome, 20 s quiet, summary after the questions).

## Decisions
D34 (Balthazar: P1/P2 before the sessions, 20 s, native later, P3/P5/P9 before Lisbon; agent choice: "least-played layer" as the rotation). D35 (welcome and summary).

## State after this session
v3.9 only on branch `balthazar/pacing-onboarding-summary`; Pages still v3.8 until merge. P1 (Barcelona session-route rewrite) not in this PR. Not tried on a real phone yet (GPS dwell, Share sheet, welcome tap unlocking audio on iPhone).

## Next steps
1. balthazar: open the branch preview on the iPhone (link in the PR), check welcome → "Começar passeio" speaks, a pause → "Ver seu passeio"; merge.
2. balthazar: send the Lisbon tester the updated guide after merge.
3. any agent: P1 rewrite batches for the Barcelona session route (separate PR), then `tts.py bcn` on the Mac (balthazar).
4. balthazar: on the next walk, stop in front of 2–3 places and check that `dwell` shows in the CSV.

## Open questions
- Is "least-played layer first" the rotation you want, or plain nearest-first now that icons are no longer forced to the front? (balthazar)

## How to verify
```
python3 scripts/sim_check.py --shots shots            # add --leaflet DIR if the CDN is blocked
python3 analise/analisa.py dados/*.csv                # new columns parou_perto, perdidas
python3 scripts/handoff.py check
```
[Measured] 2026-12-03 ~19:20 UTC: sim_check OK in Lisbon and Barcelona, light and dark (welcome once; pickNext [0, 3]; dwell one event `after` 10 s; summary 4 bars and route; no auto story inside the gap; settings 0 px overflow, was 22–32 px). Phone: branch preview `https://raw.githack.com/balthapaixao/camadas/<commit>/index.html`.

## Notes for the next agent
- `session` keeps its meaning (one id per page load); the summary counts from `S.walkFrom` (reset when the city changes).
- In the summary of sim_check runs a far dot appears: the test pushes a far story into the queue to exercise "missed". Real walks do not do that.
- `dwell` needs GPS fixes; when the browser sends none while the person stands still, the time since the last fix counts as still.
- While paused, the missed button is hidden on purpose (it lives in the summary): two buttons fit the top row at 375 px, three do not.

## Commits in this session
- `a2d4341` v3.9: 20 s quiet between stories, layers take turns, dwell log, welcome screen, walk summary (D34, D35)

## Files changed
- M	analise/analisa.py
- M	docs/BACKLOG.md
- M	docs/DECISIONS.md
- M	docs/EVENT-LOG.md
- M	docs/field-test-plan.pt.md
- M	docs/guia-lisboa.pt.md
- M	index.html
- M	scripts/sim_check.py
