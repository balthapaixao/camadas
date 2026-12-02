---
date_utc: 2026-12-02 11:25
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/field-fixes
base_commit: 338d8cd
head_commit: 0f902ce
---

# Pilot fixes

## Goal
Balthazar walked the prototype in Barcelona (pilot, 2026-12-02 07:21–07:41), sent the CSV and three notes: nothing nearby on opening, he cannot hear layer 2 or 3 alone, some stories still use the robotic voice. After the analysis he answered: app was in the background during the silent stretch; "sim" to the app-fix PR; then for audio: sample D (MP3 16k) to save space, keep it in this repo in its own folder ("depois talvez migremos"), rewrite the texts first ("fluido como uma conversa… quem normalmente irá perguntar é o usuário"), generate on his Mac.

## Done
- Pilot CSV saved as `dados/2026-12-02_balthazar_bcn_piloto.csv` and analysed (findings in D31).
- `index.html` v3.8: memory box accepts positions up to 800 m outside it; an empty search covers nothing; independent layers (`toggleLayer`, last one stays on); `hidden` / `visible` events with `away_s`, search again after coming back; `finished` carries `part`; `AUDIO_BASE` for a movable `audio/`.
- `analise/analisa.py`: completion counts only the `finished` that closes a hook.
- `scripts/sim_check.py`: box edge, empty search, independent layers, visibility events.
- Audio (D32): `scripts/tts.py` makes MP3 mono 16 kHz 16 kb/s, stores the format per file, `--style` filter, walk waypoints from the pilot; `audio/README.md` (layout, how to move it, how to generate on the Mac); UI phrases regenerated; `.venv-tts/` ignored.
- Rewrite (D33, backlog 16): `scripts/memory.py rewrite-plan`, style-2 check, rewrite batches replace entries at merge; skills `city-memory` and `memory-batch` carry the conversational style. `bcn-r001` (16 places along the walk) written from the sources and merged; `bcn-r002` planned (todo).
- Audio for the 16 rewritten places in pt, en, es (96 files, MP3 16k) generated on Balthazar's Mac in the Claude desktop VM and committed here.
- Docs: D31–D33, EVENT-LOG v3.8 notes, BACKLOG 6 and 16, camadas-ui skill, ARCHITECTURE, README, UX-REVIEW §9, field-test plan line.

## Decisions
- D31 (Balthazar): layers independent again, supersedes D21; pilot measurements; background-GPS limit.
- D32 (Balthazar): MP3 16 kb/s, all three languages, `audio/` in this repo (movable), generated on his Mac.
- D33 (Balthazar): texts talk, they do not quiz; rewrite before generating audio.

## State after this session
- On branch `balthazar/field-fixes` (PR #29); `main` / Pages still serve v3.7 until it is merged.
- Rewritten and voiced (MP3 16k): 16 places along the walk. Everything else keeps the old quiz-style text; older audio (32 kb/s) still plays where its text is unchanged; the rest uses the device voice.
- Remaining rewrite: 1,188 Barcelona + 144 Lisbon places (~83 batches of 16).
- Background GPS is a hard limit of a web app; v3.8 only measures it.

## Next steps
1. balthazar: read the pilot texts (`memoria/places/bcn.hooks.json`, entries with `"style": 2`) or hear them on the walk; say if the tone is right before more batches are written.
2. balthazar: merge PR #29; walk again with v3.8.
3. any agent / tools in parallel: rewrite batches (`memory.py rewrite-plan bcn --size 16`, then `lis`), skill `memory-batch` → "Rewrite batches"; merge one at a time.
4. balthazar: after each merged wave, run `scripts/tts.py <city> --style 2` in the Mac Terminal (`audio/README.md`) and push the audio.

## Open questions
- Balthazar: is the tone of bcn-r001 right?
- Balthazar: who writes the remaining ~83 rewrite batches — Claude in later sessions, or Cursor/Codex/others in parallel as in the memory waves?

## How to verify
- `python3 scripts/sim_check.py --shots shots` (add `--leaflet DIR` if the CDN is blocked): passed 2026-12-02 ~12:00 UTC after the audio was added; notes include "60 m outside the bcn memory box: 63 places", "independent layers: 3 alone, last one stays on, 6 toggles logged", "visibility events: ['hidden:', 'visible:0']".
- `python3 scripts/memory.py check` and `python3 scripts/handoff.py check`.
- `ffprobe audio/bcn/pt/Q47171083.hook.mp3` → 16000 Hz, 16 kb/s.
- `python3 analise/analisa.py dados/*.csv`: completion 100% per layer.
- On the phone after merge: open at Poble Sec metro and see stories listed; switch off three layers and hear only the fourth; at Ronda de Sant Antoni the stories sound conversational and natural.

## Notes for the next agent
- The box test uses the distance to the nearest point of the box; `st.cov = 0` after an empty search means the next search after 150 m.
- My earlier chat estimate of ~190 MB for full audio at 32 kb/s was wrong (~340 MB); at 16 kb/s it is ~170 MB.
- The Claude desktop VM on Balthazar's Mac kills every process when a call ends (max 180 s) and cannot stage files from `.git/`. Long generation belongs in the macOS Terminal.
- `git fetch origin main` alone does not move `origin/main`; use `git fetch origin main:refs/remotes/origin/main` before `handoff.py checkpoint`.

## Commits in this session
- `0f902ce` v3.8: places on opening, independent layers, background GPS logged (pilot fixes)

## Files changed
- M	.agents/skills/camadas-ui/SKILL.md
- M	.claude/skills/camadas-ui/SKILL.md
- M	.github/skills/camadas-ui/SKILL.md
- M	README.md
- M	analise/analisa.py
- A	dados/2026-12-02_balthazar_bcn_piloto.csv
- M	docs/ARCHITECTURE.md
- M	docs/DECISIONS.md
- M	docs/EVENT-LOG.md
- M	docs/UX-REVIEW.md
- M	docs/field-test-plan.pt.md
- M	index.html
- M	scripts/sim_check.py
- (uncommitted) M docs/BACKLOG.md
