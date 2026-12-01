# STATUS

Last updated: 2026-12-01 18:16 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-01-1816_balthazar_claude_design-skills-ux-review.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + 2-week field test (2026-12-02 → 2026-12-13, decision on 2026-12-14). Question being tested: do people prefer a guide that **converses** (hook + question, explains on request) over one that narrates, and do they want the deep layers (2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese).

## Live
- App: https://balthapaixao.github.io/camadas/ (v2.1, from `main`). Wikipedia live; OSM from static cache inside the test areas (`osm/`), live Overpass outside.
- PR check `handoff-check` active on pull requests (PR #2 merged).
- City memory: Barcelona v1 (reviewed) · Lisbon v0 (draft, review due 2026-12-10).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/design-skills-ux-review` | balthazar | Design skills (`frontend-design`, `camadas-ui`), `docs/UX-REVIEW.md`, prototype v2.2 (reaction buttons always visible, 44 px, badge contrast) | PR open — merge before 2026-12-05 |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review and merge the v2.2 PR so both cities test the same version | balthazar | before 2026-12-05 |
| 2 | Add the partner as GitHub collaborator; optionally protect `main` | balthazar | now |
| 3 | Partner: first session = `python3 scripts/handoff.py start`, read this file, short checkpoint introducing their tools | partner | after 2 |
| 4 | Recruit 5 + 5 field-test participants (Barcelona, Lisbon) | balthazar | from 2026-12-02 |
| 5 | Barcelona calibration walk (anchors, radius, voice), check v2.2 on a phone, freeze `git tag teste-bcn` | balthazar | 2026-12-05 |
| 6 | Review `memoria/lis.md` (20 items; LIS-10/12/15 need a second source) | balthazar | 2026-12-10 |
| 7 | Visual redesign per skill `camadas-ui` — only if the test says continue | any agent | after 2026-12-14 |

## Open questions
- Ship v2.2 to the test (default) or keep v2.1? (balthazar)
- Add praça's `webapp-testing` skill to automate the simulated routes? (balthazar)
- Partner GitHub handle for branch names and checkpoints? (balthazar)
- Does the partner join the field sessions, or only build? (balthazar + partner)
- Is the Lisbon trip on 2026-12-11–13 confirmed? If not, use Plan B in the test plan. (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets. Redesign the UI during the test window.
