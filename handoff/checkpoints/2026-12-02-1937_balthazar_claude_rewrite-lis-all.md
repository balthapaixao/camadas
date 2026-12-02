---
date_utc: 2026-12-02 19:37
author: balthazar
tool: Claude Code + Claude Opus 5.5
branch: balthazar/rewrite-lis
base_commit: 6d5a885
head_commit: 82c5f0a
---

# Rewrite lis all

## Goal
Balthazar: "prepare completo o de lisboa". Rewrite every Lisbon place in the approved conversational style (D33), then voice it for the trip (2026-12-11 to 13, still to be confirmed).

## Done
- Planned `lis-r001`..`lis-r009` (`memory.py rewrite-plan lis --size 16`). That is all 144 Lisbon places with text not yet in style 2; the other 59 of the 203 entries are skips.
- Wrote `memoria/places/batches/lis-r001..r009.hooks.json`: 144 places rewritten (`"style": 2`), en first, then pt and es from the en. 0 skips. `memory.py check` passes on each.
- `scripts/memory.py`: the same check fix as PR #30 (rewrite batches may overlap the city's main hooks), so `handoff.py check` passes on this branch too. The change is identical, so git merges it cleanly.
- Stacked branch `balthazar/audio-lis` (separate PR): `memory.py merge lis` plus Kokoro audio for the 144 places (864 MP3s).

## Decisions
None new. D33 applied. `care` added to Porta do Ferro (executions) and Largo do Carmo (25 April 1974). Kept the existing `care` on Aljube, São Domingos, Braganza Pantheon, Cais do Sodré disaster, Glória funicular (2025 accident), António Vieira statue (colonial debate) and Campo dos Mártires da Pátria.

## State after this session
Only on branches: `balthazar/rewrite-lis` (texts, for review) and `balthazar/audio-lis` (merge plus audio, stacked on it). `reviewed` stays false. Lisbon on `main` is unchanged until both are merged.

## Next steps
1. Balthazar: review this PR (sample in pt; check the `care` places and Glória funicular). Merge it.
2. Merge the stacked `balthazar/audio-lis` PR. If texts changed in review, rerun `.venv-tts/bin/python scripts/tts.py lis --style 2` on that branch first (it regenerates only the changed parts).
3. Run `python3 scripts/sim_check.py` on the audio branch. Playwright is not installed in this Mac's Python, so it was not run.
4. Before the trip, check the `validity` entries, which are living businesses and services: Glória funicular, Time Out Market, A Brasileira, Hot Clube, theatres.

## Open questions
- Lisbon trip dates: still 2026-12-11 to 13? (balthazar)
- Glória funicular: keep the 2025 accident in `more`, or say nothing until the service status is known? (balthazar)

## How to verify
```
python3 scripts/memory.py check memoria/places/batches/lis-r00*.hooks.json
python3 scripts/handoff.py check
```
For places with a `sources_file` (in the `.todo.json`), compare with `memoria/places/sources/<file>`. The 15 early places without one were rewritten only from their existing `current` text.

## Notes for the next agent
- Source extracts are often cut short. Some facts come from the old `current` entry, which was written from the full intro: Belmonte/Cabral 1503, Moniz descendant 1646, Pombaline cage and troop tests, Glória accident 2025, Avenida Palace guests.
- Several pairs of entries describe the same building (Santa Engrácia and National Pantheon; Desterro convent and hospital; Camões square and monument; Parque Mayer and Maria Vitória). Each was given a different angle so they do not repeat each other.
- Dates are spelled as spoken in en ("the twenty-fifth of April 1974") for Kokoro.

## Commits in this session
- `71976c4` memory: lis-r001, lis-r002 rewritten (32 places); plan lis-r001..r009; memory.py check fix from #30
- `6f4a6f1` memory: lis-r003 rewritten (16 places)
- `087bf2b` memory: lis-r004 rewritten (16 places)
- `0bfee7e` memory: lis-r005 rewritten (16 places)
- `cce3fbf` memory: lis-r006 rewritten (16 places)
- `ef44085` memory: lis-r007 rewritten (16 places)
- `b800c94` memory: lis-r008 rewritten (16 places)
- `82c5f0a` memory: lis-r009 rewritten (16 places)

## Files changed
- A	memoria/places/batches/lis-r001.hooks.json
- A	memoria/places/batches/lis-r001.todo.json
- A	memoria/places/batches/lis-r002.hooks.json
- A	memoria/places/batches/lis-r002.todo.json
- A	memoria/places/batches/lis-r003.hooks.json
- A	memoria/places/batches/lis-r003.todo.json
- A	memoria/places/batches/lis-r004.hooks.json
- A	memoria/places/batches/lis-r004.todo.json
- A	memoria/places/batches/lis-r005.hooks.json
- A	memoria/places/batches/lis-r005.todo.json
- A	memoria/places/batches/lis-r006.hooks.json
- A	memoria/places/batches/lis-r006.todo.json
- A	memoria/places/batches/lis-r007.hooks.json
- A	memoria/places/batches/lis-r007.todo.json
- A	memoria/places/batches/lis-r008.hooks.json
- A	memoria/places/batches/lis-r008.todo.json
- A	memoria/places/batches/lis-r009.hooks.json
- A	memoria/places/batches/lis-r009.todo.json
- M	scripts/memory.py
