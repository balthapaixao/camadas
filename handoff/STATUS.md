# STATUS

Last updated: 2026-12-01 22:45 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-01-2144_balthazar_claude_reactions-city-memory.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. Question being tested: do people prefer a guide that **converses** (short hook with a question, more on request) over one that narrates, and do they go deep (layers 2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese). Calendar **under review**: Balthazar asked to advance the build first (D20).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.2** on `main` (pastel design, short hooks, PT/EN/ES picker, Overpass back-off).
- In PR: **v3.5** — silent outside the city memory (D26); like/dislike act (D24); **city memory** in the test areas (D25): 15 Lisbon + 27 Barcelona places along the routes, written in English and translated to pt/es, layers from views summed across languages. Not reviewed yet.
- Tools: `scripts/sim_check.py` (route check), `tools/collect.html` (collect a city's places in all languages; runs in a browser).
- City curiosity memory: Barcelona v1 (reviewed) · Lisbon v0 (draft).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/reactions-city-memory` | balthazar | v3.3 reactions, v3.4 city memory, v3.5 memory-only, `scripts/memory.py` + skill `memory-batch` (parallel writing), D24–D27 | PR open — review the 42 texts, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review `memoria/places/lis.hooks.json` and `bcn.hooks.json` (facts, tone, pt/es); set `"reviewed": true` | balthazar | next |
| 2 | Merge, then listen on the phone in PT, EN and ES on both simulations | balthazar | after 1 |
| 3 | On your Mac: `python3 scripts/memory.py collect bcn`, `collect lis`, `plan bcn`, `plan lis`; commit in one PR | balthazar | after merge |
| 4 | Assign batches to tools in parallel ("Cursor: bcn-001..003, skill memory-batch"); a different model reviews each batch PR; `memory.py merge` one at a time | balthazar + any tools | after 3 |
| 5 | Re-plan the field-test calendar; both cities on the same version | balthazar | after 2 |
| 6 | Calibration walk in Barcelona: hook length, depth control, radius, voice; then tag `teste-bcn` | balthazar | per new calendar |
| 7 | Recruit 5 + 5 participants; review `memoria/lis.md` | balthazar | per new calendar |
| 8 | When Overpass is back: widen the OSM cache (backlog 13) | balthazar | when Overpass answers |
| 9 | Add the partner as collaborator; optionally protect `main` | balthazar | any time |

## Open questions
- English pivot rewrite vs closer to the source wording: Balthazar decides later.
- Batch size 20, nearest-to-route first: right? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)
- Spoken "Conta mais" cue only on the first story, or the first 2–3? (balthazar)
- New field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
- Partner GitHub handle; does the partner join sessions? (balthazar + partner)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets. Run the two cities on different app versions. Hard-code UI text outside `I18N`. Write a memory text without opening its sources, or tick `reviewed` as an agent.
