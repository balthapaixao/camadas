---
date_utc: 2026-12-06 13:57
author: balthazar
tool: Claude Code + Claude Opus 5.5
branch: balthazar/version-footer
base_commit: 6040988
head_commit: 7a09514
---

# Gòtic walk (v3.9) and version in the Settings footer

## Goal
Balthazar walked in Barcelona today ("o teste de hoje será pelo gotico") on v3.9 and asked to show the app version in the UI ("coloca a versão no rodapé") and where to put the CSV.

## Done
- `index.html` **v3.9.1**: `APP_VERSION` shown as the last hint line of Ajustes (`#appVer`). No CSV or behaviour change.
- `dados/2026-12-06_balthazar_bcn_gotico.csv`: today's walk, session `ow2mfh`, app v3.9. The phone export also held the 2026-12-02 pilot rows (session `qh04o3`, already in `dados/2026-12-02_balthazar_bcn_piloto.csv`); they were removed so `analisa.py dados/*.csv` does not count them twice.
- [Measured] walk 12:43–13:44 local, 4.0 km, 53 min moving (`run_s` 3186), **61 stories** (59 distinct in the summary), 39 auto / 22 opened by hand, 23 "Conta mais", 9 skip, 1 like, 57 missed (49 of them layer 3), 14 `dwell`.
- [Measured] route: Poble Sec → Av. Paral·lel → Nou de la Rambla (Palau Güell) → Ferran / Sant Felip Neri / Pl. del Pi → La Rambla → Carrer de l'Hospital → Sant Antoni Abat → Poble Sec. It did **not** pass the session route (Pl. Catalunya → Catedral → Born), so the 82 places rewritten for the sessions were not tested.
- [Measured] voice: 10 Kokoro, 51 device voice. All 51 device-voice stories are places without `"style": 2` and without audio (expected under D33); 0 places with audio fell back to the device voice. The 10 Kokoro were the Paral·lel stretch (pilot walk batches) and Sant Antoni Abat.
- [Measured] `analisa.py`: completion layers 2–3 minus 0–1 = +5 p.p. (target ≥ −10); like balance layers 2–3 = +4% (target > 0). One person, one walk: indicative only.

## Decisions
None.

## State after this session
- `main` / Pages: v3.9. This branch: v3.9.1 (PR #40), not merged.
- Outside the curated routes, 84% of what Balthazar heard today was old-style text in the robotic voice. Memory coverage, not code, is what limits the Raval and lower Gòtic.

## Next steps
1. balthazar: merge PR #40; check Ajustes shows `v3.9.1-2026-12-06`.
2. balthazar: tell how today felt (pacing with 20 s gaps, robotic voice vs Kokoro, which stories were good or wrong). That is what the CSV cannot say.
3. balthazar: walk the session route itself (Pl. Catalunya → Born) to hear the 82 rewritten places before the sessions.
4. any agent: rewrite batches for the Raval and lower Gòtic (today's route): `rewrite-plan bcn` along this CSV's trail, then `tts.py`.

## Open questions
- 49 layer-3 stories were missed in 53 min: with the 20 s gap, the dense Raval drops most layer-3 houses. Fine, or turn layer 3 down where density is high? (balthazar)
- Tester code was `10`, not `B0`. Use `B0` for Balthazar's own walks? (balthazar)

## How to verify
```
python3 scripts/sim_check.py --shots shots   # OK both routes, light and dark, app=v3.9.1-2026-12-06
python3 analise/analisa.py dados/2026-12-06_balthazar_bcn_gotico.csv
```
On the phone after merge: Ajustes, last line `v3.9.1-2026-12-06`.

## Notes for the next agent
- The phone's CSV export contains every session stored on the device; split by `session` before committing.
- `narrated.key` has an `m:` prefix; strip it before looking up `audio/bcn.json` or `bcn.hooks.json`.
- Playwright needed `python3 -m playwright install chromium-headless-shell` after an update.

## Commits in this session
- `7a09514` v3.9.1: show APP_VERSION in the Settings footer

## Files changed
- M	index.html
- (uncommitted) ?? .DS_Store
- (uncommitted) ?? dados/2026-12-06_balthazar_bcn_gotico.csv
- (uncommitted) ?? shots/
