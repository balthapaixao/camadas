# STATUS

Last updated: 2026-12-02 06:30 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-0622_balthazar_claude_missed-stories.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona test (D28): a **practical test**, Balthazar alone, his usual walk from metro Poble Sec to the end of Carrer de Balmes, no fixed route. The memory does not cover most of it yet (backlog 17). No field data yet (`dados/` empty).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.5** on `main`. Memory merged (PR #25): Lisbon 144 places with text, Barcelona 1,204; `reviewed: false`.
- In PR (`balthazar/missed-stories`): **v3.6**, missed stories (backlog 3); "Ouvir agora" no longer cuts a story silently; D28; backlog reorganised by phase.
- [Measured] New route vs memory: 15 stories within 60 m of Balmes from Pelai to Aragó, **0 from Aragó to Pl. Kennedy (~2.6 km)**; until backlog 17, use the live switch in Ajustes there.
- Checks: `sim_check.py` OK both routes, light and dark (v3.6 branch). Partner added to the GitHub repo (2026-12-02).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/missed-stories` | balthazar | v3.6 missed stories, D28, backlog | PR open — try on the phone, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the missed-stories PR; try "Ver N perdidas" on the phone | balthazar | now |
| 2 | First practical walk (metro Poble Sec → end of Balmes) with the live switch on; export the CSV to `dados/` | balthazar | as soon as 1 is merged |
| 3 | **Backlog 17**: memory + OSM cache in a band around the walk (extend `bcn` area in the 4 files, collect, plan, batches, merge); the CSV of the first walk shows the real path | any agent with internet + balthazar | after 2 |
| 4 | **Backlog 16** (rewrite questions and jargon) for the stories along the walk; human sets `reviewed` | any agent + balthazar | after 3 |
| 5 | Update the simulated `bcn` route in `index.html` to the walk | any agent | after 3 |
| 6 | Lisbon and participant sessions: still in the plan? Re-plan the calendar | balthazar | open |
| 7 | Clean up merged branches on GitHub | balthazar | any time |

## Open questions
- Does the solo practical walk replace the 5 + 5 participant sessions, or come before them? (balthazar)
- Voice: device voices for the test (recommended), Kokoro pre-generated, or paid cloud? (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16 (balthazar).
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items.
