# STATUS

Last updated: 2026-12-03 17:55 UTC · by balthazar via Claude Opus 5.5 (claude.ai) · checkpoint `handoff/checkpoints/2026-12-03-1751_balthazar_claude_ux-study.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main`. Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 139 places in style 2 with audio after `audio-bcn-2` (PRs #33, #34). Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/ux-study` | balthazar | UX study: `docs/UX-STUDY-2026-12.md`, sketches `docs/ux/`, backlog 18–25. Docs only | PR, read §0 and §6, merge |
## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Read the UX study §0 and §6, answer its four questions, merge `ux-study`; send the Lisbon guide (github.com/balthapaixao/camadas/blob/main/docs/guia-lisboa.pt.md) to the tester | balthazar | now |
| 1b | If agreed: **P1** rewrite the Barcelona **session route** in style 2 (0 of 92 nearby stories rewritten, 89 quiz) + audio; **P2** pacing rule and **P3** `dwell` log before the participant sessions | any agent + balthazar | before the sessions |
| 2 | Lisbon tester walks Baixa → Chiado (code `L0`) and sends the CSV | Lisbon tester | no date |
| 3 | Walk Poble Sec → Balmes again | balthazar | any time |
| 4 | More bcn batches: `rewrite-plan bcn --size 16 --max 4 --start 10` (~1,060 places left) | Claude / tools in parallel | any time |
| 5 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | any time |
| 6 | Participant sessions (D29), Barcelona and Lisbon: re-plan, recruit | balthazar | after the walk works |
## Open questions
- UX study (`docs/UX-STUDY-2026-12.md` §6): P1/P2 before the Barcelona sessions? Quiet ~20 s between stories? Native shell now or only if the test says continue? Which of P3/P5/P9 before the Lisbon tester? (balthazar)
- Lisbon: field test by a person who lives there (Balthazar, 2026-12-02), route Baixa → Chiado, no dates. Will that person also run the 5 Lisbon sessions? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)
## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
