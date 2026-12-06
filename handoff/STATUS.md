# STATUS

Last updated: 2026-12-06 14:00 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-06-1357_balthazar_claude_gotic-walk-version-footer.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8. Second walk on v3.9 (2026-12-06, Poble Sec → Raval → lower Gòtic, 4 km, 61 stories): 51 of 61 in the device voice because the route was outside the style-2 places.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.9** on `main` (D34, D35); v3.9.1 (version in the Ajustes footer) in PR #40. UX study merged (`docs/UX-STUDY-2026-12.md`, PR #36); Balthazar answered its questions (D34). Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 139 places in style 2 with audio after `audio-bcn-2` (PRs #33, #34). Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/version-footer` | balthazar | v3.9.1: version in Ajustes footer; CSV of the 2026-12-06 walk | PR #40, merge |
## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge PR #40; send the Lisbon guide (github.com/balthapaixao/camadas/blob/main/docs/guia-lisboa.pt.md) to the tester | balthazar | now |
| 1b | **P1**: walk the session route (Pl. Catalunya → Born) to hear the 82 rewritten places; review the 6 batches r010..r015 | balthazar | before the sessions |
| 2 | Lisbon tester walks Baixa → Chiado (code `L0`) and sends the CSV | Lisbon tester | no date |
| 3 | Rewrite + audio for the Raval and lower Gòtic (route of the 2026-12-06 CSV) | Claude / tools in parallel | any time |
| 4 | More bcn batches: `rewrite-plan bcn --size 16 --max 4 --start 16` (~1,000 places left) | Claude / tools in parallel | any time |
| 5 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | any time |
| 6 | Participant sessions (D29), Barcelona and Lisbon: re-plan, recruit | balthazar | after the walk works |
## Open questions
- 2026-12-06 walk: 49 layer-3 stories missed in 53 min (20 s gap, dense Raval). Keep, or lower layer 3 where dense? How did the pacing feel? (balthazar)
- v3.9 picks the least-played layer first (D34). Keep it, or plain nearest-first? (balthazar)
- Lisbon: field test by a person who lives there (Balthazar, 2026-12-02), route Baixa → Chiado, no dates. Will that person also run the 5 Lisbon sessions? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)
## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
