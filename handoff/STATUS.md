# STATUS

Last updated: 2026-12-02 06:50 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-0610_balthazar_claude_kokoro-voice.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. The memory for both test boxes is written (D27, 96 batches by Cursor) and merged in PR; **quality review pending**.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.5** on `main` with the full memory (PR #25): Lisbon 144 places with text, Barcelona 1,204. `reviewed: false`.
- In PR (`balthazar/kokoro-voice`): **v3.6 natural voice** (D28) — Kokoro audio pre-generated for the route corridors; device voice elsewhere.
- Checks: `memory.py check` OK (1,935 places); `sim_check.py` OK both routes, light and dark.
- Partner added to the GitHub repo (2026-12-02).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/kokoro-voice` | balthazar | v3.6: `scripts/tts.py` (Kokoro), `audio/` for the route corridors, app plays files with fallback, Media Session; D28 | PR open — listen on the iPhone, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the kokoro-voice PR; on the iPhone check the Kokoro voice, earphone skip, lock screen | balthazar | now |
| 2 | **Backlog 16**: rewrite repetitive / un-guessable questions ("Who designed…", "When was…") and jargon, in parallel batches against `sources/`; then human review sets `reviewed` | any agent + balthazar | before the field test |
| 3 | Decide hosting for the full audio (~330 MB), then `python3 scripts/tts.py lis` / `bcn` on the Mac (hours, resumable). Google Cloud TTS stays as the next voice upgrade (backlog 6) | balthazar | next |
| 4 | Re-plan the field-test calendar; calibration walk in Barcelona; tag `teste-bcn` | balthazar | after 2 |
| 5 | Recruit 5 + 5 participants; review `memoria/lis.md` | balthazar | per new calendar |
| 6 | When Overpass is back: widen the OSM cache (backlog 13; only matters with the live switch on) | balthazar | low |
| 7 | Clean up merged branches on GitHub (memory-bcn-*, memory-lis-*, older feature branches) | balthazar | any time |

## Open questions
- Voices: Dora or Alex for pt/es, Heart (US) or Emma (UK) for en? Where to host the full audio set? (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16. (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Hard-code UI text outside `I18N`. Run the two cities on different app versions.
