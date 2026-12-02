# STATUS

Last updated: 2026-12-01 23:16 UTC · by balthazar via Cursor + Composer · checkpoint `handoff/checkpoints/2026-12-01-2316_balthazar_cursor_parallel-memory-waves.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. City memory coverage = product (D26). Parallel batch writing (D27) for the full boxes is **done as PRs**; review + merge into `*.hooks.json` next.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.5** on `main`.
- On `main`: original 15 lis + 27 bcn hooks (unreviewed) + batches **bcn-001..010** + full place lists and all todos.

## In progress (branches / PRs)
All remaining batches have open PRs (`reviewed: false`):

| PRs | Coverage |
|---|---|
| #7–#8 | bcn-011..020 (P0 route) |
| #9–#10 | lis-001..010 (full Lisbon box) |
| #11–#23 | bcn-021..086 (rest of Barcelona box) |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review memory PRs #7–#23 (vs `sources/`); human sets `reviewed` | balthazar | next |
| 2 | Merge those PRs to `main` | balthazar | after 1 |
| 3 | `memory.py merge lis` then `merge bcn` (alone), then `sim_check.py` | any agent | after 2 |
| 4 | Re-plan field-test calendar; calibration walk BCN | balthazar | later |
| 5 | Partner collaborator / protect `main` | balthazar | any time |

## Open questions
- English pivot rewrite vs closer to source wording (after sampling PRs)
- Field-test dates; Lisbon trip still 2026-12-11–13?
- Partner GitHub handle

## Do not
- Push to `main` directly. Run `memory.py merge` in parallel or before review. Tick `reviewed` as an agent. Write memory text without sources.
