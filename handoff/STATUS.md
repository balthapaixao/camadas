# STATUS

Last updated: 2026-12-01 18:35 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-01-1835_balthazar_claude_redesign-v3.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. Question being tested: do people prefer a guide that **converses** (short hook, more on request) over one that narrates, and do they go deep (layers 2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese). Calendar (2026-12-02 → 12-13, decision 12-14) is **under review**: Balthazar asked to advance the build first (D20).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v2.2** on `main`. v3.2 waits in PR (`balthazar/redesign-v3`). Public Overpass was fully down on 2026-12-01 19:50; inside the test areas OSM comes from the static cache.
- PR check `handoff-check` runs on pull requests. Route check: `python3 scripts/sim_check.py`.
- City memory: Barcelona v1 (reviewed) · Lisbon v0 (draft; LIS-10/12/15 need a second source).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/redesign-v3` | balthazar | v3.2: language picker PT/EN/ES (D23), pastel strata design, Overpass back-off (D22), short hooks + "Conta mais" by parts, depth control, `webapp-testing` + `scripts/sim_check.py`, D19–D21 | PR open — review on your phone, then merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge v3 PR after trying it on the phone with sound (both simulations) | balthazar | next |
| 2 | Re-plan the field-test calendar now that v3 replaces v2 (both cities must run the same version) | balthazar | after 1 |
| 3 | Calibration walk in Barcelona with v3: hook length, depth control found without help?, radius, voice; then tag `teste-bcn` | balthazar | per new calendar |
| 4 | Recruit 5 + 5 participants (Barcelona, Lisbon) | balthazar | per new calendar |
| 5 | Review `memoria/lis.md` | balthazar | before Lisbon sessions |
| 6 | Filter metro lines in Barcelona (D4 pending: "Línea 6" still plays) | any agent | before calibration |
| 6b | When Overpass is back: widen the OSM cache beyond the test boxes (backlog 13) | balthazar (script runs on his machine) | when Overpass answers |
| 7 | Add the partner as collaborator; optionally protect `main` | balthazar | any time |
| 8 | After the test, if it passes: offline Writer + Verifier for real hooks (Wikipedia openings are definitions) | any agent | after decision |

## Open questions
- Thresholds per city and language? Lisbon in Spanish has 0 icons; Barcelona without Catalan has fewer neighbourhood stories (D23). (balthazar)
- Hook 260 / part 320 characters: right while walking? (balthazar, on the calibration walk)
- Spoken "Conta mais" cue only on the first story, or the first 2–3? (balthazar)
- New field-test dates? Is the Lisbon trip still 2026-12-11–13? (balthazar)
- Partner GitHub handle; does the partner join sessions? (balthazar + partner)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets. Run the two cities on different app versions. Hard-code UI text outside `I18N`. Add violet/lavender, caps labels or "·" meta strings to the UI.
