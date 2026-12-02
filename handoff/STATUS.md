# STATUS

Last updated: 2026-12-02 06:05 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-0559_balthazar_claude_memory-merge.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. The memory for both test boxes is written (D27, 96 batches by Cursor) and merged in PR; **quality review pending**.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.5** on `main`. On `main` the app still speaks only the first 42 places (15 Lisbon, 27 Barcelona): the batch texts are in `memoria/places/batches/` until the merge PR lands.
- In PR (`balthazar/memory-merge`): batches merged into the city files — Lisbon 144 places with text (59 skipped), Barcelona 1,204 (528 skipped). `reviewed: false`.
- Checks: `memory.py check` OK (1,935 places); `sim_check.py` OK both routes, light and dark.
- Partner added to the GitHub repo (2026-12-02).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/memory-merge` | balthazar | `memory.py merge lis` + `merge bcn`; backlog 16 (weak point of the texts); voice options | PR open — listen on the preview, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the memory-merge PR; listen in PT/EN/ES on both simulations | balthazar | now |
| 2 | **Backlog 16**: rewrite repetitive / un-guessable questions ("Who designed…", "When was…") and jargon, in parallel batches against `sources/`; then human review sets `reviewed` | any agent + balthazar | before the field test |
| 3 | Choose a voice option (device voices / Kokoro pre-generated / paid cloud); then `scripts/tts.py` (backlog 6) | balthazar, then any agent | next |
| 4 | Re-plan the field-test calendar; calibration walk in Barcelona; tag `teste-bcn` | balthazar | after 2 |
| 5 | Recruit 5 + 5 participants; review `memoria/lis.md` | balthazar | per new calendar |
| 6 | When Overpass is back: widen the OSM cache (backlog 13; only matters with the live switch on) | balthazar | low |
| 7 | Clean up merged branches on GitHub (memory-bcn-*, memory-lis-*, older feature branches) | balthazar | any time |

## Open questions
- Voice: device voices, Kokoro (free, pre-generated) or a paid cloud voice? (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16. (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Hard-code UI text outside `I18N`. Run the two cities on different app versions.
