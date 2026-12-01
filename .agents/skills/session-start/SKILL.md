---
name: session-start
description: Load the shared project context at the beginning of any work session in the Camadas repo, before changing anything. Use whenever a new chat, agent or tool starts working here, or after switching from another tool.
---

# Session start

The other human and their AI tools cannot see your chat or memory, and you cannot see theirs. The repo is the only shared memory.

## Steps

1. Run `python3 scripts/handoff.py start`. If you cannot run commands, read in this order:
   - `handoff/STATUS.md`
   - the two newest files in `handoff/checkpoints/` (sorted by filename; ignore `TEMPLATE.md` and `README.md`)
   - the headings of `docs/DECISIONS.md`
2. Check git: current branch, uncommitted changes, whether the branch is behind `origin/main` (`git fetch` then `git status -sb`). If you are on `main`, create a branch `<author>/<topic>` before editing.
3. Look at **Open questions** in STATUS and in the latest checkpoint. If one of them blocks the task, ask the human first.
4. Reply to your human, in their language, with:
   - 3 lines: current phase, what is live, what the last session left for you;
   - what you plan to do and which files you expect to touch;
   - any question you need answered. Ask whenever anything is ambiguous; do not guess on product decisions.
5. Only then start working.

## Don't
- Don't trust your own tool's memory over the repo; if they disagree, the repo wins and you say so.
- Don't re-decide something already in `docs/DECISIONS.md` without telling the human and proposing a new entry.
