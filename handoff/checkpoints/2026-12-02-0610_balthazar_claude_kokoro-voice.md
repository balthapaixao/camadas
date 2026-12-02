---
date_utc: 2026-12-02 06:10
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/kokoro-voice
base_commit: b6704e3
head_commit: 2233861
---

# Natural voice with Kokoro, pre-generated from the city memory

## Goal
Balthazar (07:05): "Siga com mudanças pras vozes do Kokoro, mas deixe a anotação de melhora via Google Cloud".

## Done
- `scripts/tts.py`: Kokoro-82M through kokoro-onnx (model files from the kokoro-onnx GitHub release, cached in `~/.cache/camadas-tts/`); voices pt `pf_dora`, en `af_heart`, es `ef_dora`; MP3 mono 24 kHz 32 kb/s; manifest `audio/<city>.json` with an FNV-1a hash per text (incremental, resumable); `ui` for interface phrases; `--near-route`, `--dry-run`, `--limit`.
- Audio generated: interface phrases (12); Lisbon places ≤ 60 m from the simulated route (16 places × 3 languages × hook + more = 96 files); Barcelona places ≤ 25 m from the simulated Gòtic route (270 files); **Balthazar's practical walk (D28)**: places with text within 60 m of Poble Sec → Balmes, **Portuguese only** (44 places, 88 files) — the walker's language first.
- Merged `main` (PR #26, v3.6 missed stories and D28, made in a parallel Claude session) into this branch: the voice became **v3.7 / D30**; conflicts resolved in `index.html` (playNow uses `hush()`), DECISIONS, EVENT-LOG, BACKLOG (their reorganisation kept, row 6 = this voice work), STATUS.
- `index.html` v3.7: `say()` plays parts in sequence (hook + cue), natural file when present and its hash matches, else device voice; single `<audio>` unlocked by the "Começar" tap; `hush()` stops both; Media Session (earphone / lock screen: next = skip, pause, play); setting "Voz natural (Kokoro) quando houver" (on); `tts` field on narrated/deeper.
- `sim_check.py`: mocks `playAudio`, checks the files it would play exist; fixed a Playwright quirk (an evaluate string ending in a function gets called).
- Docs: D30; backlog 6 keeps **Google Cloud TTS** as the next improvement (prices, free tier, blind comparison, pt-PT voice); EVENT-LOG (`tts`); README; AGENTS (command, `audio/`).
- Sent Balthazar five samples (pt Dora / pt Alex / es Dora / en Heart / en-GB Emma) of the Praça do Comércio hook.

## Decisions
- D30 — Kokoro audio pre-generated from the memory; Google Cloud as the next step. (Numbered D30 because parallel sessions took D28 for the Barcelona walk and D29 for keeping the participant sessions.)

## State after this session
- Branch `balthazar/kokoro-voice`, PR #27 open (v3.7 after merging main).
- [Measured] sim_check OK in both routes, light and dark; Lisbon: 4 of 4 stories per run played natural files.
- [Measured] generation speed in the Claude workspace (2 CPUs): ~7–8 s per file, about real time; size ~4 KB per second of speech. Corridor audio in this PR: a few MB per city.
- Not done: audio for the rest of the memory (~23 h of speech, ~330 MB at this bitrate). Not heard on a real iPhone yet (autoplay unlock, lock-screen controls).

## Next steps
1. Listen to the samples; if a voice is wrong, change `VOICE` in `scripts/tts.py` and regenerate (balthazar).
2. Merge; on the iPhone, start "Simular Lisboa": the voice should be Kokoro from the first story; lock the screen and use the earphone button to skip. On the real walk (Poble Sec → Balmes, PT) the covered stretch already speaks with Kokoro (balthazar).
3. Decide hosting for the full audio (repo grows by ~330 MB; options: keep in repo for the test boxes only, GitHub release assets, or object storage) (balthazar).
4. Generate the rest on the Mac: `pip install kokoro-onnx soundfile`, then `python3 scripts/tts.py lis` and `python3 scripts/tts.py bcn` (hours; resumable) (balthazar).
5. Backlog 16 rewrite → regenerate only the changed texts (the hash does it) (any agent).
6. Later: Google Cloud TTS engine in `scripts/tts.py` for a blind comparison (backlog 6).

## Open questions
- Voices: Dora (female) or Alex (male) for pt and es; Heart (US) or Emma (UK) for en? (balthazar)
- Where to host the full audio set? (balthazar)

## How to verify
- `python3 scripts/handoff.py check`; `python3 scripts/sim_check.py` → OK.
- `python3 scripts/tts.py lis --dry-run` → "0 to generate" for the corridor.
- Phone: https://raw.githack.com/balthapaixao/camadas/balthazar/kokoro-voice/index.html → "Simular Lisboa" → "Começar passeio": "Vamos lá." and the first stories in the Kokoro voice; Ajustes → turn off "Voz natural" to compare with the phone voice.
- CSV: `tts` = `kokoro` on narrated stories with audio.

## Notes for the next agent
- Text and audio must stay in step: never edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py` for that city; the app ignores files whose hash no longer matches, so a stale file is never played (it falls back to the device voice).
- `play()` builds the hook as `"<title>. <hook>"`; `spoken()` in `tts.py` must produce exactly the same string.
- The UI phrases in `tts.py` (`UI`) must match `I18N` in `index.html` (go, cue, cueAnswer, noMore).

## Commits in this session
- see the PR

## Files changed
- A scripts/tts.py, audio/ (ui, lis, bcn corridor)
- M index.html (v3.7), scripts/sim_check.py
- M docs/DECISIONS.md, docs/BACKLOG.md, docs/EVENT-LOG.md, README.md, AGENTS.md, handoff/STATUS.md
