# STATUS

Last updated: 2026-12-02 07:05 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-0610_balthazar_claude_kokoro-voice.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona test (D28): a **practical test**, Balthazar alone, his usual walk from metro Poble Sec to the end of Carrer de Balmes, no fixed route. The memory does not cover most of it yet (backlog 17). No field data yet (`dados/` empty).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.6** on `main` (missed stories, PR #26). Memory merged (PR #25): Lisbon 144 places with text, Barcelona 1,204; `reviewed: false`.
- In PR (`balthazar/kokoro-voice`, #27): **v3.7 natural voice** (D29) — Kokoro audio pre-generated (`scripts/tts.py`); device voice where there is no file yet.
- [Measured] Walk vs memory: 15 stories within 60 m of Balmes from Pelai to Aragó, **0 from Aragó to Pl. Kennedy (~2.6 km)**; until backlog 17, use the live switch in Ajustes there.
- Partner added to the GitHub repo (2026-12-02).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/kokoro-voice` | balthazar | v3.7: `scripts/tts.py`, `audio/` (interface, Lisbon route ≤ 60 m, Gòtic route ≤ 25 m, Balmes band), playback with fallback, Media Session; D29 | PR #27 open — listen on the iPhone, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge PR #27; on the iPhone check the Kokoro voice, earphone skip, lock screen | balthazar | now |
| 2 | First practical walk (metro Poble Sec → end of Balmes) with the live switch on; export the CSV to `dados/` | balthazar | after 1 |
| 3 | **Backlog 17**: memory + OSM cache in a band around the walk (extend `bcn` area, collect, plan, batches, merge); then `scripts/tts.py bcn` for the new texts | any agent with internet + balthazar | after 2 |
| 4 | **Backlog 16** (rewrite questions and jargon) for the stories along the walk; human sets `reviewed`; regenerate their audio (the hash finds them) | any agent + balthazar | after 3 |
| 5 | Decide hosting for the full audio (~330 MB for the whole memory); generate the rest on the Mac (`scripts/tts.py lis`, `bcn`; hours, resumable) | balthazar | when the memory is stable |
| 6 | Update the simulated `bcn` route in `index.html` to the walk | any agent | after 3 |
| 7 | Lisbon and participant sessions: still in the plan? Re-plan the calendar | balthazar | open |
| 8 | Clean up merged branches on GitHub | balthazar | any time |

## Open questions
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? Google Cloud TTS stays as the next upgrade (backlog 6). (balthazar)
- Where to host the full audio set (repo, release assets, object storage)? (balthazar)
- Does the solo practical walk replace the 5 + 5 participant sessions, or come before them? (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16 (balthazar).
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items.
