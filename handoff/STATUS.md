# STATUS

Last updated: 2026-12-01 22:10 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-01-2144_balthazar_claude_reactions-city-memory.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. Question being tested: do people prefer a guide that **converses** (short hook with a question, more on request) over one that narrates, and do they go deep (layers 2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese). Calendar **under review**: Balthazar asked to advance the build first (D20).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.2** on `main` (pastel design, short hooks, PT/EN/ES picker, Overpass back-off).
- In PR: **v3.4** — like/dislike act (D24); **city memory** in the test areas (D25): 15 Lisbon + 27 Barcelona places along the routes, written in English and translated to pt/es, layers from views summed across languages. Not reviewed yet.
- Tools: `scripts/sim_check.py` (route check), `tools/collect.html` (collect a city's places in all languages; runs in a browser).
- City curiosity memory: Barcelona v1 (reviewed) · Lisbon v0 (draft).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/reactions-city-memory` | balthazar | v3.3 reactions, v3.4 city memory, tools/collect.html, D24–D25 | PR open — review the 42 texts, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review `memoria/places/lis.hooks.json` and `bcn.hooks.json` (facts, tone, pt/es); set `"reviewed": true` | balthazar | next |
| 2 | Merge, then listen on the phone in PT, EN and ES on both simulations | balthazar | after 1 |
| 3 | Write the other 57 places along the Barcelona route; then the rest of both boxes (backlog 14) | any agent (skill `city-memory`) | next sessions |
| 4 | Save the full place lists from `tools/collect.html` into `memoria/places/` (memory layer for every place in the boxes) | balthazar or any agent with a browser | before calibration |
| 5 | Re-plan the field-test calendar; both cities on the same version | balthazar | after 2 |
| 6 | Calibration walk in Barcelona: hook length, depth control, radius, voice; then tag `teste-bcn` | balthazar | per new calendar |
| 7 | Recruit 5 + 5 participants; review `memoria/lis.md` | balthazar | per new calendar |
| 8 | When Overpass is back: widen the OSM cache (backlog 13) | balthazar | when Overpass answers |
| 9 | Add the partner as collaborator; optionally protect `main` | balthazar | any time |

## Open questions
- English pivot written by Claude: right quality, or keep closer to the source wording? (balthazar, after review)
- Outside the test areas: keep reading live Wikipedia, or stay silent until the memory covers it? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)
- Spoken "Conta mais" cue only on the first story, or the first 2–3? (balthazar)
- New field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
- Partner GitHub handle; does the partner join sessions? (balthazar + partner)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets. Run the two cities on different app versions. Hard-code UI text outside `I18N`. Write a memory text without opening its sources, or tick `reviewed` as an agent.
