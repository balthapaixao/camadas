---
date_utc: 2026-12-09 10:21
author: balthazar
tool: Claude Code + Claude Opus 5.5
branch: balthazar/rewrite-bcn-7
base_commit: cd2b5a1
head_commit: 18f04e1
---

# Barcelona rewrite batches r059..r066 (style 2, with addresses)

## Goal
Balthazar: "PR FEITO" (PR #46 merged), continuing with the next 8 Barcelona rewrite batches, nearest the walk, with the D37 address rule. Also asked for short tester instructions for a second Barcelona tester (given in chat, code `B0`; not saved to the repo).

## Done
- `rewrite-plan bcn --size 16 --max 8 --start 59`: 128 places (Còdols and Lledó, Sant Pere Més Baix and the Basses de Sant Pere dye works, Carders and Montanyans, Princesa and Montcada with the Picasso Museum palaces, Rec Comtal and Cortines, Sant Agustí Vell, Portal Nou, Avinyó, Carabassa and Gignàs, Regomir, Plaça del Duc de Medinaceli, Portal de la Pau and Columbus, Via Laietana, Eixample: Bailèn, Girona, Alí Bei, Passeig de Sant Joan, Plaça de Tetuan).
- All 128 rewritten in style 2, none skipped. 96 open with street and number, a range or a corner; 32 have no tag (streets, squares, convents that are gone, the Rec Comtal, museums and monuments with no number in the source).
- Merged into `memoria/places/bcn.hooks.json`. Barcelona now: 977 places in style 2, 734 with address, 166 still in the old style.
- `audio/`: Kokoro files for the 128 places (hook and more × pt, en, es), generated with `.venv-tts/bin/python scripts/tts.py bcn --style 2`.
- `care` kept from the old entries: US Navy sailors memorial (1977 accident), Xalet del Moro (former brothel), Amical de Mauthausen, Carrer del Sotstinent Navarro (1809 execution). Plaça de Tetuan names the 1860 battle without taking a side.
- Self-review against sources corrected: "Paris pins" (source: puntes de París, wire nails), "Archduke Charles" for Vilana-Perles (source: Carles III d'Aragó), "in the Raval" for Carrer d'en Robador, "public" wash houses, "the publisher" Antoni Bergnes, the Sant Francesc expulsion year (ca says 1836, es 1835; ca used), the Serra heirs, the Casa Mauri dowry, "four floors above the shop" at Carders 43, "This street follows the Rec Comtal".

## Decisions
None new (D33, D37 applied).

## State after this session
- Only on branch `balthazar/rewrite-bcn-7`. `reviewed` stays false.
- Description-only houses were kept with one line about what to look at (Casa Jaume ses Fonts, Montcada 9-11; Carrer de Milans), not skipped. This follows the old entries; the open question on description-only houses still stands.
- Two pairs describe the same building from different angles: Palau Gomis and the European Museum of Modern Art; Palau del Marquès de Llió / Palau Nadal and the Museum of World Cultures.

## Next steps
1. balthazar: merge this PR.
2. balthazar: send the B0 tester the route Pl. Catalunya → Rambla → Pi → Bisbe → Sant Jaume → Santa Caterina → Palau de la Música; collect the CSV.
3. balthazar or a second model: review r016..r066 against `memoria/places/sources/` (skill `memory-batch` §5).
4. any agent: the last batches, `rewrite-plan bcn --size 16 --start 67` (166 places left, about 11 batches).

## Open questions
- Spoken address at the start: keep, shorten, or move to a visible line? (balthazar, after the next walk)
- Description-only houses: one line about what to look at, or skip? (balthazar)

## How to verify
```
python3 scripts/memory.py check memoria/places/bcn.hooks.json
.venv-tts/bin/python scripts/tts.py bcn --style 2 --dry-run   # expect 0 to generate
python3 scripts/sim_check.py --shots shots                    # OK both routes, light and dark
```

## Notes for the next agent
- Batch numbering: merge deletes batch files, so pass `--start 67` next.
- `scripts/tts.py` needs the project venv: `.venv-tts/bin/python`, not the system `python3` (no kokoro_onnx there).
- Pass `--style 2`: without it `tts.py bcn` also voices the 165 old-style places (990 files that the next rewrite replaces). This session made that mistake, deleted those files and regenerated with `--style 2`.
- The tester code `B0` is for the second Barcelona tester; `B1`..`B5` stay reserved for the participant sessions.

## Commits in this session
- 06c9349 memory: bcn-r059..r066 in style 2 with address tags (D33, D37)
- 349b18c Merge bcn-r059..r066 into bcn.hooks.json
- 18f04e1 audio: Kokoro voice for bcn-r059..r066 (pt, en, es)
- (this commit) handoff: checkpoint and STATUS for bcn-r059..r066

## Files changed
- M  memoria/places/bcn.hooks.json (128 places rewritten; batch files r059..r066 added then removed by merge)
- M  audio/bcn.json, A audio/bcn/{pt,en,es}/*.mp3 (768 files)
- A  handoff/checkpoints/2026-12-09-1021_balthazar_claude_rewrite-bcn-r059-r066.md
- M  handoff/STATUS.md
