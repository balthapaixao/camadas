# STATUS

Last updated: 2026-12-01 18:00 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-01-1800_balthazar_claude_handoff-kit.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + 2-week field test (2026-12-02 → 2026-12-13, decision on 2026-12-14). Question being tested: do people prefer a guide that **converses** (hook + question, explains on request) over one that narrates, and do they want the deep layers (2–3)? Plan and pass/fail criteria: `docs/field-test-plan.pt.md` (Portuguese).

## Live
- App: https://balthapaixao.github.io/camadas/ (v2.1, from `main`). Wikipedia live; OSM from static cache inside the test areas (`osm/`), live Overpass outside.
- City memory: Barcelona v1 (reviewed) · Lisbon v0 (draft, review due 2026-12-10).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/handoff-kit` | balthazar | AGENTS.md, handoff protocol, skills, `scripts/handoff.py`, docs in English | PR open, needs review |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review and merge the handoff-kit PR; add the partner as GitHub collaborator; enable the PR check (`git mv scripts/ci/handoff-check.yml .github/workflows/`, push from your Mac) | balthazar | now |
| 2 | Partner: first session = run `python3 scripts/handoff.py start`, read this file, write a short checkpoint introducing their tools | partner | after 1 |
| 3 | Recruit 5 + 5 field-test participants (Barcelona, Lisbon) | balthazar | from 2026-12-02 |
| 4 | Barcelona calibration walk (anchors, radius, voice) and freeze `git tag teste-bcn` | balthazar | 2026-12-05 |
| 5 | Review `memoria/lis.md` (20 items; LIS-10/12/15 need a second source) | balthazar | 2026-12-10 |

## Open questions
- Partner GitHub handle for branch names and checkpoints? (balthazar)
- Does the partner join the field sessions, or only build? (balthazar + partner)
- Is the Lisbon trip on 2026-12-11–13 confirmed? If not, use Plan B in the test plan. (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Regenerate `osm/` by hand. Commit secrets.
