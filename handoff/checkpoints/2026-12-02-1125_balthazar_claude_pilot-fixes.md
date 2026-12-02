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
Balthazar walked the prototype in Barcelona (pilot, 2026-12-02 07:21–07:41), sent the CSV and three notes: nothing nearby on opening, he cannot hear layer 2 or 3 alone, some stories still use the robotic voice. Asked to organise the fixes; then answered: the app was in the background during the silent stretch; "tudo nos três idiomas local, e me ajude a encontrar uma forma de otimizar isso"; "sim" to the PR with the app fixes, CSV and housekeeping.

## Done
- Pilot CSV saved as `dados/2026-12-02_balthazar_bcn_piloto.csv` and analysed (findings in D31).
- `index.html` v3.8:
  - memory box accepts positions up to 800 m outside it (he started 60 m south of the Barcelona box and got 0 places);
  - an empty search no longer counts as 800 m covered (the next GPS fix 150 m on searches again);
  - layers independent again (`toggleLayer`, last one stays on), saved sets load as they are; label "Camadas" / "Layers" / "Capas";
  - `hidden` / `visible` events (`away_s`) while walking; after coming back the next GPS fix searches again;
  - `finished` carries `part` for "Conta mais" parts.
- `analise/analisa.py`: completion counts only the `finished` that closes a hook (it showed 300% on the pilot).
- `scripts/sim_check.py`: new checks for the box edge (pilot start point finds 63 places), empty search, independent layers, visibility events; saved set [1,3] now loads as [1,3].
- Docs: D31, `docs/EVENT-LOG.md` (v3.8 notes, new events), `camadas-ui` skill (layer control), ARCHITECTURE, README, UX-REVIEW §9, field-test plan line.
- Audio size study for the full memory in three languages (numbers in `docs/BACKLOG.md` item 6); listening samples sent to Balthazar in chat (not in the repo).

## Decisions
- D31 (Balthazar): layers independent again, supersedes D21; also records the pilot measurements and the background-GPS limit.
- Balthazar: generate Kokoro audio for the whole memory in pt, en and es, kept in GitHub, optimised for size (backlog 6). Codec, repo layout and order are still open (below).

## State after this session
- On branch `balthazar/field-fixes` only; `main` / Pages still serve v3.7 until the PR is merged.
- Audio still covers only the Gòtic route, Lisbon route and pt near the straight Poble Sec → Balmes line; the rest of the memory speaks with the device voice.
- Background GPS is a hard limit of a web app; v3.8 only measures it.

## Next steps
1. balthazar: review and merge this PR; walk again with v3.8 and check that places appear on opening and layers switch alone.
2. balthazar: listen to the samples (A MP3 32k today, B Opus 16k, C Opus 12k, D MP3 16k) and pick a codec; say which phone/browser he uses (Opus needs iOS Safari 17.4+).
3. any agent, after (2) and the open questions: switch `scripts/tts.py` and the app to the chosen format, rewrite hooks if chosen (backlog 16), then generate the whole memory (~19 h on 2 CPUs here; faster on Balthazar's Mac).

## Open questions
- Balthazar: codec (by ear) and his phone/browser.
- Balthazar: audio in this repo, or in a separate `camadas-audio` repo on the same github.io origin (history can be squashed on each regeneration)?
- Balthazar: rewrite the question-style hooks (backlog 16) before generating, so the audio is not made twice?
- Balthazar: generate on his Mac (device shell) or here in chunks?

## How to verify
- `python3 scripts/sim_check.py --shots shots` (add `--leaflet DIR` if the CDN is blocked): passed 2026-12-02 11:2x UTC, both routes light and dark; notes include "60 m outside the bcn memory box: 63 places", "independent layers: 3 alone, last one stays on, 6 toggles logged", "visibility events: ['hidden:', 'visible:0']".
- `python3 analise/analisa.py dados/*.csv`: completion 100% on layers 1–3 (was 300%/125%).
- `python3 scripts/handoff.py check`.
- On the phone after merge: open the app at Poble Sec metro (outside the box) and see stories listed; tap Ícones, Conhecidos, Cidade off and hear only Bairro.

## Notes for the next agent
- The box test uses the distance to the nearest point of the box, not a padded rectangle; keep it that way so corners behave.
- `st.cov = 0` after an empty search is on purpose: the refetch rule is `dist >= max(MIN_REFETCH, cov-200)`, so 0 means 150 m.
- My earlier chat estimate of ~190 MB for full audio was wrong; at today's MP3 32 kb/s it is ~340 MB (D30 was right). Use the backlog numbers.
- `git fetch origin main` alone does not move `origin/main`; `handoff.py checkpoint` then picks an old base. Use `git fetch origin main:refs/remotes/origin/main`.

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
