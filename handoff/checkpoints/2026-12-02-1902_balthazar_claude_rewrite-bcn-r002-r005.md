---
date_utc: 2026-12-02 19:02
author: balthazar
tool: Claude Code + Claude Opus 5.5
branch: balthazar/rewrite-bcn
base_commit: 6d5a885
head_commit: e7a9e71
---

# Rewrite bcn r002 r005

## Goal
Balthazar approved the tone of the 16 rewritten walk stories ("tom aprovado, pode começar as levas de reescrita") and asked to start the rewrite batches (D33, backlog 16), walk first. Before that: Kokoro set up on the Mac (`.venv-tts`, Python 3.12.14, ffmpeg via brew); dry-run showed nothing to generate.

## Done
- `memoria/places/batches/bcn-r002.hooks.json`: 15 places rewritten (`"style": 2`), 1 skip.
- `bcn-r003.hooks.json`: 13 rewritten, 3 skips. Planned `bcn-r003`..`r005` with `memory.py rewrite-plan bcn --size 16 --max 3`.
- `bcn-r004.hooks.json`: 16 rewritten.
- `bcn-r005.hooks.json`: 16 rewritten.
- Total: 60 places rewritten in en, then pt and es from the English; 4 skips. `memory.py check` passes on all four.

## Decisions
None new. Applied D33 as written. Judgment calls a reviewer should check:
- Houses whose source is only a facade description (Casa Joan Canas, Casa Domènech i Estapà, Casa Gustau Peyra) became `skip`: nothing worth saying aloud.
- Casa-fàbrica La Paloma became `skip`: truncated source, same plot history as Casa-fàbrica Molins next door.
- `care` added to Casa del General (the 1714 surrender, a fact in the source that the old text left out), Adoratrius (1909 and 1936 attacks) and Cases Guardiola (1909 fire).

## State after this session
Only on branch `balthazar/rewrite-bcn` (PR). Not merged into `memoria/places/bcn.hooks.json` yet, so the app and audio are unchanged. `reviewed` stays false. About 1,120 bcn places and all of Lisbon remain to rewrite.

## Next steps
1. Balthazar: read or hear a sample of the four batches; review skips and `care` entries; merge the PR.
2. Any agent, on its own branch, after the merge: `python3 scripts/memory.py merge bcn` then `python3 scripts/sim_check.py`; PR.
3. Claude (on the Mac): `.venv-tts/bin/python scripts/tts.py bcn --style 2` (~60 places x 3 languages x 2 parts), commit `audio/`, PR.
4. Next rewrite batches: `memory.py rewrite-plan bcn --size 16 --max N`, starting at bcn-r006, walk first.

## Open questions
- Should description-only houses always become `skip`, or get one line pointing at what to look at? (balthazar)
- Who writes the remaining ~70 bcn and ~13 lis batches: Claude only, or other tools in parallel? (balthazar)

## How to verify
```
python3 scripts/memory.py check memoria/places/batches/bcn-r00[2-5].hooks.json
python3 scripts/handoff.py check
```
For each place, open `memoria/places/sources/<sources_file>` (named in the `.todo.json`) next to the hooks: every claim must be there, or in the old `current` text built from it.

## Notes for the next agent
- Some source extracts are cut short. A few facts come from the old `current` entry, which was written from the full intro (allowed by the skill): Numbar espresso machines, Escofet left in 2009, the Coliseum's first sound film, the Olivetti dates 1960–64, the Avinguda de la Llum corridor under El Triangle.
- Dates are written as spoken ("the first of November 1968" / "primeiro de novembro"), so Kokoro reads them naturally.
- In pt, "modernisme" is said as "modernismo catalão, o art nouveau daqui", because Brazilian "modernismo" means something else.
- The writing helper lived in the scratchpad (not committed). Each batch is a dict of id -> [hook, more] per language, folded into the `.todo.json` structure, keeping title, sources, confidence, care and validity from `current`.

## Commits in this session
- `47b67aa` memory: bcn-r002 rewritten in conversational style (15 places, 1 skip)
- `249bb12` memory: bcn-r003 rewritten (13 places, 3 skips); plan bcn-r004, bcn-r005
- `4d3acc2` memory: bcn-r004 rewritten (16 places)
- `e7a9e71` memory: bcn-r005 rewritten (16 places)

## Files changed
- A	memoria/places/batches/bcn-r002.hooks.json
- A	memoria/places/batches/bcn-r003.hooks.json
- A	memoria/places/batches/bcn-r003.todo.json
- A	memoria/places/batches/bcn-r004.hooks.json
- A	memoria/places/batches/bcn-r004.todo.json
- A	memoria/places/batches/bcn-r005.hooks.json
- A	memoria/places/batches/bcn-r005.todo.json
