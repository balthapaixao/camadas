---
date_utc: 2026-12-02 06:22
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/missed-stories
base_commit: 2233861
head_commit: e7e8c4d
---

# Missed stories (v3.6), Barcelona test route, backlog reorganised

## Goal
Balthazar (pt): "adicione o item 3, a rota do teste será do Poble Sec ao final da Carrer de Balmes, e organize o arquivo" — build backlog 3 (missed stories), record the new Barcelona test route, reorganise `docs/BACKLOG.md`.

## Done
- `index.html` v3.6: stories dropped from the queue (person walked away before they played) go to a missed list. A button "Ver N perdidas" appears in the top row of the player; the dialog lists title + "Passou aqui às HH:MM." + "Ouvir agora". PT/EN/ES in `I18N`. List cleared on city, language and live-switch change. New event `missed` (once per story).
- Root-cause fix found by the new check: `playNow` ("Ouvir agora" in the map popup, and now in the list) cut the playing story with no log (silent cut, D7). It now logs `skip` with `trigger=replaced`.
- `scripts/sim_check.py`: forces one far story out of the queue and checks button, list, `narrated`/`trigger=missed`, and that the played story leaves the list.
- `docs/EVENT-LOG.md`: `missed`, `trigger=missed`, `skip`/`replaced`, v3.6 notes.
- D28 (route) + `docs/field-test-plan.pt.md` §3 route line.
- `docs/BACKLOG.md` grouped by phase (before test / after test / when there is a reason / done), IDs kept stable; new item 17; item 16 limited to the route; 3 moved to done.

## Decisions
- D28: Barcelona test is a practical test: Balthazar alone, whole stretch, his usual walk from metro Poble Sec to the end of Carrer de Balmes, no fixed route, no anchors (decided by Balthazar; the measurements in it are the agent's).

## State after this session
- Only on branch `balthazar/missed-stories` (PR). `main`/Pages still v3.5.
- [Measured] `sim_check.py`: OK both routes, light and dark; missed=1 per run (forced).
- [Measured] Top row at 375 px with "Ver 12 perdidas" + status + Pausar: buttons 44 px; the status wraps to 3 lines (sheet ~20 px taller). Acceptable, watch it on the phone.
- [Measured] New route vs memory: 15 stories within 60 m of Balmes from Pelai to Aragó, 0 from Aragó to Pl. Kennedy (~2.6 km). Box south edge 41.374 cuts the south of Poble-sec (76 stories in Poble-sec inside the box). The simulated `bcn` route in `index.html` is still the old Gòtic one.
- Not done: backlog 17 (memory + OSM along the route) — needs internet for `memory.py collect`/`sources` and then writing batches.

## Next steps
1. Merge this PR; on the phone, walk a few blocks and open "Ver N perdidas" (balthazar).
2. First practical walk with the live switch on (D26) for the uncovered part; export the CSV to `dados/` (balthazar).
3. Backlog 17: extend `bcn` area (a band around Balmes; the first walk's CSV shows the real path), `collect`, `plan`, batches, `merge`, `osm_cache.py` (any agent with internet + balthazar review).
4. Backlog 16 for route stories only; human sets `reviewed` (any agent + balthazar).
5. Update the simulated `bcn` route in `CITIES` to the real route once 17 lands (any agent).

## Open questions
- Answered by Balthazar: start at metro Poble Sec; only he walks, the whole stretch; no fixed route (his usual way), so no anchors.
- Answered: the solo walk comes before the participant sessions, which stay (5 + 5, fixed routes; Barcelona Gòtic/Born).

## How to verify
- `python3 scripts/sim_check.py --shots shots` → OK; look at `shots/missed-bcn-light.png`.
- Phone: https://raw.githack.com/balthapaixao/camadas/balthazar/missed-stories/index.html → Simular Barcelona → Começar passeio → tap the map far away while a story plays → "Ver 1 perdida" → Ouvir agora. Registro → Baixar CSV: rows `missed`, `narrated` with `trigger=missed`, `skip` with `trigger=replaced`.

## Notes for the next agent
- Backlog numbers are IDs; do not renumber (next free: 18).
- `skip` rows with `trigger=replaced` are not "Pular" taps; `analise/analisa.py` still counts them as skips (not changed).
- Balmes geometry came from Overpass (183 ways, 2026-12-02); Nominatim returns only partial segments.
- The memory box is duplicated in four files (`index.html`, `memory.py`, `osm_cache.py`, `tools/collect.html`); change them together.

## Commits in this session
- `e7e8c4d` v3.6: missed stories (backlog 3); Barcelona test route Poble-sec to end of Balmes (D28); backlog reorganised

## Files changed
- M	docs/BACKLOG.md
- M	docs/DECISIONS.md
- M	docs/EVENT-LOG.md
- M	docs/field-test-plan.pt.md
- M	index.html
- M	scripts/sim_check.py
