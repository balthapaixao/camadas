---
date_utc: 2026-12-02 21:30
author: balthazar
tool: Claude Code + Claude Opus 5.5
branch: balthazar/rewrite-bcn-2
base_commit: 71fcea6
head_commit: 75e2878
---

# Rewrite bcn r006 r009

## Goal
Balthazar (2026-12-02): "2 - mantem, 3 - pra que viagem?, 4 - siga, instalado". Keep the Glória funicular accident in the text; there is no Lisbon trip; continue the Barcelona rewrite batches; Playwright is installed.

## Done
- `sim_check.py` run on `main` after PRs #32 and #33: OK on both routes, light and dark, v3.8, Kokoro audio playing in both cities.
- Planned and wrote `bcn-r006`..`bcn-r009`: 63 places rewritten in style 2 and 1 skip (Cases Josep Domènech, facade description only). `memory.py check` passes on each.
- `scripts/memory.py rewrite-plan --start N`. `merge` deletes batch files, so after the bcn merge numbering restarted at r001; I deleted the wrongly named plan and replanned from r006. The skill `memory-batch` now documents `--max` and `--start` (mirrors synced).

## Decisions
Balthazar, 2026-12-02: keep the 2025 accident in the Glória funicular text (lis, Q99636), with its existing `care`. There is no Lisbon trip; the "Lisbon trip 2026-12-11–13" question in STATUS came from an earlier session and was wrong, so I removed it. No `docs/DECISIONS.md` entry: content choice only.

## State after this session
Branch `balthazar/rewrite-bcn-2` (PR). Not merged into `bcn.hooks.json`, so the app is unchanged. Lisbon is complete on `main`. Barcelona on `main` has 76 places in style 2 with audio.

## Next steps
1. Balthazar: review the PR, then merge it.
2. Claude on the Mac, on its own branch: `memory.py merge bcn` + `tts.py bcn --style 2` (~378 MP3s) + `sim_check.py`.
3. Next batches: `memory.py rewrite-plan bcn --size 16 --max 4 --start 10`.

## Open questions
- How is Lisbon tested in the field, if nobody goes there? Simulation only, or a participant in Lisbon? (balthazar)
- Description-only houses: still `skip` by default. (balthazar)

## How to verify
```
python3 scripts/memory.py check memoria/places/batches/bcn-r00[6-9].hooks.json
python3 scripts/handoff.py check
```
Compare a few places with `memoria/places/sources/<sources_file>` from the `.todo.json`.

## Notes for the next agent
- After any `merge`, plan with `--start`, otherwise names repeat (bcn-r001..r005 already exist in git history).
- Some sources are cut short; a few facts come from the old `current` entry (Oro del Rhin café, Can Damians caryatids, Granyer sculptures, Olympia flooding the ring with water, Cinema Urgell closing because of piracy and the cultural VAT).

## Commits in this session
- `85271da` memory: bcn-r006 rewritten (16 places); plan r006..r009; memory.py rewrite-plan --start
- `c6836ff` memory: bcn-r007 rewritten (15 places, 1 skip)
- `8382b70` memory: bcn-r008 rewritten (16 places)
- `75e2878` memory: bcn-r009 rewritten (16 places); memory-batch skill: --max and --start for rewrite-plan

## Files changed
- M	.agents/skills/memory-batch/SKILL.md
- M	.claude/skills/memory-batch/SKILL.md
- M	.github/skills/memory-batch/SKILL.md
- A	memoria/places/batches/bcn-r006.hooks.json
- A	memoria/places/batches/bcn-r006.todo.json
- A	memoria/places/batches/bcn-r007.hooks.json
- A	memoria/places/batches/bcn-r007.todo.json
- A	memoria/places/batches/bcn-r008.hooks.json
- A	memoria/places/batches/bcn-r008.todo.json
- A	memoria/places/batches/bcn-r009.hooks.json
- A	memoria/places/batches/bcn-r009.todo.json
- M	scripts/memory.py
