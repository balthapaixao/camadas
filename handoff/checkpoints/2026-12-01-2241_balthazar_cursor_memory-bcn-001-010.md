---
date_utc: 2026-12-01 22:41
author: balthazar
tool: Cursor + Composer
branch: balthazar/memory-bcn-001-010
base_commit: c3b230b
head_commit: 00cd0a2
---

# Memory batches bcn-001..010

## Goal
Balthazar: write batches `bcn-001` to `bcn-010` with the skill `memory-batch`.

## Done
- Included the already-run `collect` + `plan` for Barcelona and Lisbon: updated `memoria/places/bcn.json` / `lis.json`, and all `memoria/places/batches/{bcn,lis}-*.todo.json` (bcn-001..086, lis-001..010).
- Fetched Wikipedia intros: `memoria/places/sources/bcn-001.json` … `bcn-010.json`.
- Wrote hooks (English pivot → pt-BR / es): `memoria/places/batches/bcn-001.hooks.json` … `bcn-010.hooks.json`.
- [Measured] Totals across the ten batches: **153 written**, **47 skipped** (events, institutions, disappeared sites, thin sources, wrong city). `reviewed: false` on all.
- [Measured] `python3 scripts/memory.py check` OK on each of the ten files; `python3 scripts/handoff.py check` OK.

## Decisions
none

## State after this session
- `main` / Pages: **v3.5** (PR #5 merged) with the first 15 Lisbon + 27 Barcelona hooks in `memoria/places/*.hooks.json` (still unreviewed).
- This branch only: full place lists + batch plan + sources and hooks for bcn-001..010. **Not merged into** `bcn.hooks.json` yet (`memory.py merge` waits for review + merge of batch PRs, one city at a time).
- Remaining Barcelona batches bcn-011..086 and all Lisbon batches are still `todo`.

## Next steps
1. Review the ten batch files (facts vs `sources/`, tone, pt/es); only a human sets `"reviewed": true` (balthazar or a different model commenting on the PR).
2. Assign more batches in parallel (`bcn-011…`, `lis-001…`) with skill `memory-batch` (any tool).
3. After batch PRs land, run `python3 scripts/memory.py merge bcn` on its own branch, then `sim_check.py` (balthazar / any agent — never parallel with another merge).
4. Review the original 42 texts in `lis.hooks.json` / `bcn.hooks.json` (balthazar).
5. Re-plan the field-test calendar; calibration walk in Barcelona (balthazar).

## Open questions
- Batch size 20, nearest-to-route first: right? (balthazar)
- English pivot rewrite vs closer to the source wording — decide after reviewing a few batch PRs (balthazar)
- Is Centre Excursionista de Catalunya (bcn-007 Q3753211) a walkable place story or should it be skipped as institution HQ? (balthazar)
- New field-test dates; Lisbon trip still 2026-12-11–13? (balthazar)

## How to verify
- `python3 scripts/memory.py check memoria/places/batches/bcn-001.hooks.json` (repeat for 002–010) → OK
- `python3 scripts/handoff.py check` → OK
- Open a hooks file next to its `sources/` twin and spot-check three places: every claim in the source; question answered by `more`; pt/es match en.

## Notes for the next agent
- Do not run `memory.py merge` until the batch files are reviewed and on `main`; merge one city at a time on its own branch.
- Sources files stay after merge (provenance). Batch `.hooks.json` files are removed by merge.
- Skips are intentional and must stay in the batch file so status stays `written` and merge knows the place was handled.
- Never set `"reviewed": true` as an agent.

## Commits in this session
- `00cd0a2` memory: write Barcelona batches bcn-001..010 from Wikipedia sources

## Files changed
- A	memoria/places/batches/bcn-001.hooks.json … bcn-010.hooks.json (+ all bcn/lis `*.todo.json`)
- M	memoria/places/bcn.json, lis.json
- A	memoria/places/sources/bcn-001.json … bcn-010.json
