# STATUS

Last updated: 2026-12-01 22:41 UTC · by balthazar via Cursor + Composer · checkpoint `handoff/checkpoints/2026-12-01-2241_balthazar_cursor_memory-bcn-001-010.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. Question being tested: do people prefer a guide that **converses** (short hook with a question, more on request) over one that narrates, and do they go deep (layers 2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese). Calendar **under review**: Balthazar asked to advance the build first (D20).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.5** on `main` (silent outside city memory; like/dislike; PT/EN/ES; Overpass back-off).
- City memory on `main`: 15 Lisbon + 27 Barcelona hooks along the routes (`memoria/places/*.hooks.json`) — **not reviewed** yet.
- Tools: `scripts/sim_check.py`, `tools/collect.html`, `scripts/memory.py` (collect · plan · sources · check · merge · status), skill `memory-batch`.
- City curiosity memory: Barcelona v1 (reviewed) · Lisbon v0 (draft).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/memory-bcn-001-010` | balthazar | Full bcn/lis place lists + batch plan; sources + hooks for **bcn-001..010** (153 written / 47 skipped) | PR open — review texts vs sources |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review PR `memory: bcn-001..010` (facts, tone, pt/es vs `sources/`); human sets `"reviewed": true` per batch if OK | balthazar | next |
| 2 | Assign more batches in parallel (`bcn-011…`, `lis-001…`) with skill `memory-batch` | balthazar + any tools | now |
| 3 | After batch PRs merge: `memory.py merge bcn` (alone), then `sim_check.py` | any agent | after 1 |
| 4 | Review original 42 texts in `lis.hooks.json` / `bcn.hooks.json` | balthazar | soon |
| 5 | Re-plan the field-test calendar; both cities on the same version | balthazar | after phone listen |
| 6 | Calibration walk in Barcelona: hook length, depth control, radius, voice; then tag `teste-bcn` | balthazar | per new calendar |
| 7 | Recruit 5 + 5 participants; review `memoria/lis.md` | balthazar | per new calendar |
| 8 | When Overpass is back: widen the OSM cache (backlog 13) | balthazar | when Overpass answers |
| 9 | Add the partner as collaborator; optionally protect `main` | balthazar | any time |

## Open questions
- English pivot rewrite vs closer to the source wording: Balthazar decides after reviewing batch PRs.
- Batch size 20, nearest-to-route first: right? (balthazar)
- Centre Excursionista (bcn-007 Q3753211): place story or skip as institution? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)
- Spoken "Conta mais" cue only on the first story, or the first 2–3? (balthazar)
- New field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
- Partner GitHub handle; does the partner join sessions? (balthazar + partner)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets. Run the two cities on different app versions. Hard-code UI text outside `I18N`. Write a memory text without opening its sources, or tick `reviewed` as an agent. Run `memory.py merge` in parallel with another merge.
