---
date_utc: 2026-12-01 18:07
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/enable-pr-check
base_commit: 3583676
head_commit: 1fa93f5
---

# Enable the PR check workflow

## Goal
Enable the read-only PR check. Balthazar's `git mv scripts/ci/handoff-check.yml .github/workflows/` failed because the destination folder did not exist (git mv does not create folders) and, in some attempts, because the PR was not merged yet.

## Done
- PR #1 (handoff kit) was merged by Balthazar (`902f78b`); he then removed the two header comment lines of the staged workflow directly on `main` (`3583676`).
- On this branch: created `.github/workflows/` and moved `scripts/ci/handoff-check.yml` there; updated the repo layout in `docs/ARCHITECTURE.md`; updated `handoff/STATUS.md`; this checkpoint.

## Decisions
none

## State after this session
- Branch `balthazar/enable-pr-check` exists **only on Balthazar's Mac**: commits were made locally because the agent's GitHub token cannot push workflow files. It must be pushed by Balthazar.
- Once the PR is open, GitHub runs the workflow on the PR itself (pull_request events use the workflow from the PR), so this PR is also the first test of the check.

## Next steps
1. Balthazar: `git push -u origin balthazar/enable-pr-check`, open the PR on GitHub, confirm the `handoff-check` job is green, merge.
2. Balthazar: add the partner as collaborator if not done yet.
3. Partner: first session per `handoff/STATUS.md`.

## Open questions
- Partner GitHub handle? — Balthazar.
- Squash or merge commits? (with squash, keep `Agent:`/`Checkpoint:` trailers in the final PR message) — Balthazar + partner.

## How to verify
```bash
python3 scripts/handoff.py check     # OK locally
```
On GitHub: the PR shows a `handoff-check / check` job; it must pass. To see it fail on purpose, open a throwaway PR without a checkpoint.

## Notes for the next agent
- Commit `3583676` ("add") went straight to `main`; it only removed two comment lines from the staged workflow. From now on, use branches even for one-line changes; the workflow will flag missing checkpoints on PRs but cannot stop direct pushes (that needs a branch protection rule on `main`, a setting only Balthazar can turn on).
- Agents running in Claude's cloud workspace cannot push anything under `.github/workflows/` (token lacks the `workflow` scope); prepare such changes locally and let a human push.

## Commits in this session
- `1fa93f5` Enable the read-only handoff check on pull requests

## Files changed
- R100	scripts/ci/handoff-check.yml	.github/workflows/handoff-check.yml
- M	docs/ARCHITECTURE.md
