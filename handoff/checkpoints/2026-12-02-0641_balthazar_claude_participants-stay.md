---
date_utc: 2026-12-02 06:41
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/participants-stay
base_commit: 6513e38
head_commit: 1fcce63
---

# D29: solo walk first, participant sessions stay

## Goal
Balthazar: "vem antes, mantém os participantes" (the solo walk of D28 comes before the participant sessions, which stay). Follow-up to PR #26, merged before this commit was pushed.

## Done
- D29 appended to `docs/DECISIONS.md`.
- `docs/field-test-plan.pt.md` §3: solo walk labelled "antes das sessões"; participant sessions keep the Gòtic/Born route and anchors.
- `handoff/STATUS.md`: next action 6 = participant sessions as planned; open question removed.
- Merged D28 and the 2026-12-02-0622 checkpoint left untouched (append-only / immutable).

## Decisions
- D29 (Balthazar): solo walk first; participant sessions stay (5 + 5, fixed routes; Barcelona Gòtic/Born).

## State after this session
- `main`: v3.6 (PR #26). This branch only changes docs.
- First CI run of this PR failed: no new checkpoint on the branch; this file fixes it.

## Next steps
1. Merge this PR (balthazar).
2. First practical walk, metro Poble Sec → end of Balmes, live switch on; CSV to `dados/` (balthazar).
3. Backlog 17, then 16 (any agent + balthazar).

## Open questions
none

## How to verify
- `python3 scripts/handoff.py check` → OK.
- Read D29 in `docs/DECISIONS.md` and §3 of `docs/field-test-plan.pt.md`.

## Notes for the next agent
- CI requires a new checkpoint on every branch with commits, even a docs-only follow-up.
- PR #26 was merged while a commit was still being pushed; check `git merge-base --is-ancestor <sha> main` after a merge.

## Commits in this session
- `9db2e05` D28: the solo walk comes before the participant sessions, which stay as planned
- `1fcce63` Record the change as D29; leave merged D28 and checkpoint untouched

## Files changed
- M	docs/DECISIONS.md
- M	docs/field-test-plan.pt.md
- M	handoff/STATUS.md
