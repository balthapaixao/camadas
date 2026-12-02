---
date_utc: 2026-12-02 05:59
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/memory-merge
base_commit: b6704e3
head_commit: 5ed85ef
---

# Merge all memory batches into the city files

## Goal
Balthazar (06:57): merge the memory batches on a branch, commit, PR, update checkpoints; note the weak point of the batch texts for later review; update STATUS (partner now added to the repo); and: are there less robotic voices?

## Done
- `python3 scripts/memory.py merge lis` then `merge bcn` on branch `balthazar/memory-merge`: 96 batch files folded into `memoria/places/lis.hooks.json` (203 places: 144 with text, 59 skipped) and `bcn.hooks.json` (1,732: 1,204 with text, 528 skipped). Batch files removed; the 96 `sources/` files stay as provenance.
- Backlog 16: the weak point of the Cursor texts (repetitive "who designed / when" questions, jargon), with numbers. Backlog 14 marked done. Backlog 6 reframed: pre-generated neural audio.
- STATUS rewritten (main state after PRs #5–#24; partner added).

## Decisions
- None new. Merge done before review on purpose (Balthazar asked), so the texts can be heard; `reviewed` stays false.

## State after this session
- [Measured] `memory.py check`: OK, 2 files, 1,935 places. `sim_check.py`: OK in both routes, light and dark (Barcelona: 6 stories from the memory per run).
- [Measured] `bcn.hooks.json` is 1.67 MB (482 KB gzipped): the app downloads it once when entering the Barcelona box. Fine on 4G; watch it if the memory grows.
- [Measured] sample of 4 random places: facts match the sources; style dense and technical (backlog 16).

## Next steps
1. Merge this PR; listen on the phone in PT/EN/ES on both simulations (balthazar).
2. Rewrite pass for backlog 16 (questions you can guess on the spot, no jargon), in parallel batches; then human review sets `reviewed` (any agent + balthazar).
3. Choose a voice option (below) and, if pre-generated audio, write `scripts/tts.py` (any agent).
4. Re-plan the field test; calibration walk in Barcelona (balthazar).

## Open questions
- Voice: stay with device voices, pre-generate with an open model (Kokoro, free), or a paid cloud voice? (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; Lisbon trip still 2026-12-11–13? (balthazar)

## How to verify
- `python3 scripts/memory.py check` → OK; `python3 scripts/sim_check.py` → OK.
- Phone, branch preview: https://raw.githack.com/balthapaixao/camadas/balthazar/memory-merge/index.html → "Simular Barcelona" → "Começar passeio": many more stories than before (status shows hundreds nearby); try EN and ES.

## Notes for the next agent
- Voice options researched 2026-12-02 (for backlog 6): Kokoro-82M (Apache 2.0, open weights; voices for Spanish, Brazilian Portuguese and English; runs on CPU; a fine-tuned pt-PT voice exists separately); Piper (MIT engine, but each voice carries its own dataset licence, many non-commercial); Google Cloud TTS (WaveNet/Standard about $4 per million characters, Neural2 about $16, Chirp 3 HD about $30, with a monthly free tier). [Measured] The whole memory is 1.15 M characters (hook + more, pt + en + es; hooks alone 0.52 M). Audio for everything at ~32 kbps is a few hundred MB: generate hooks first, or host audio outside the repo.
- `memory.py status` counts batch files as "with text" even before merge; after this merge it matches the city files.

## Commits in this session
- (this commit)

## Files changed
- M memoria/places/lis.hooks.json, memoria/places/bcn.hooks.json
- D memoria/places/batches/* (merged)
- M docs/BACKLOG.md, handoff/STATUS.md
