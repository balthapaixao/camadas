---
date_utc: 2026-12-01 23:16
author: balthazar
tool: Cursor + Composer
branch: balthazar/memory-waves-status
base_commit: d8a7e49
head_commit: pending
---

# Parallel memory waves bcn + lis

## Goal
Implement the parallel-batch plan: merge PR #6, then write all remaining bcn and lis batches in waves of ~5 with parallel writers.

## Done
- Merged PR #6 (`bcn-001..010` + full collect/plan) to `main`.
- Wrote and opened PRs for every remaining batch:
  - P0: #7–#10 (`bcn-011..020`, `lis-001..010`)
  - P1/P2: #11–#23 (`bcn-021..086` in waves; #20 is 071..074, #23 is 075..080)
- Fetched `sources/` for all written batches. All hooks pass `memory.py check`. `reviewed: false` everywhere.

## Decisions
none (followed D27; kept wave PRs of ~5 as in the plan / PR #6 convention)

## State after this session
- `main`: v3.5 + batches bcn-001..010 + all todos.
- **17 open memory PRs** (#7–#23) covering every remaining batch. Not merged into `*.hooks.json` yet.
- Do **not** run `memory.py merge` until review.

## Next steps
1. Cross-model / human review of PRs #7–#23 (facts vs sources); human sets `reviewed: true` (balthazar).
2. Merge batch PRs to `main` (order flexible; files do not conflict).
3. On a dedicated branch: `python3 scripts/memory.py merge lis` then `merge bcn` (one at a time), then `sim_check.py`.
4. Field-test calendar / calibration (balthazar).

## Open questions
- English pivot quality bar after sampling a few PRs (balthazar)
- Field-test dates (balthazar)

## How to verify
- `gh pr list --state open` → #7–#23 memory waves
- Per PR: `python3 scripts/memory.py check` on its hooks files
- `python3 scripts/handoff.py check`

## Notes for the next agent
- Wave PRs are independent (no shared file edits). Safe to merge in any order.
- `memory.py merge <city>` must be alone and only after hooks are on `main`.
- High skip rates in some far-from-route batches (thin Catalan stubs) are expected.
- Never set `reviewed: true` as an agent.

## Commits in this session
- PR #6 merge to main; then one commit per wave branch (#7–#23).

## Files changed
- `memoria/places/batches/{bcn,lis}-*.hooks.json` (via PRs)
- `memoria/places/sources/{bcn,lis}-*.json` (via PRs)
- `handoff/STATUS.md`, this checkpoint
