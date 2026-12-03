# STATUS

Last updated: 2026-12-03 20:50 UTC · by balthazar via Claude Opus 5.5 (claude.ai) · checkpoint `handoff/checkpoints/2026-12-03-2045_balthazar_claude_bcn-session-route.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main`; **v3.9** in PR (D34, D35). UX study merged (`docs/UX-STUDY-2026-12.md`, PR #36); Balthazar answered its questions (D34). Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 139 places in style 2 with audio after `audio-bcn-2` (PRs #33, #34). Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/pacing-onboarding-summary` | balthazar | **v3.9** (D34, D35): 20 s quiet, layers take turns, `dwell` log, welcome screen, "Ver seu passeio" | PR: check the preview on the iPhone, merge |
| `balthazar/bcn-session-route` | balthazar | P1: Barcelona session route in style 2 (82/82, 0 questions) + Kokoro audio pt/en/es; stacked on v3.9 | PR: merge after v3.9 |
## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Check v3.9 on the iPhone (preview link in the PR), merge; then send the Lisbon guide (github.com/balthapaixao/camadas/blob/main/docs/guia-lisboa.pt.md) to the tester | balthazar | now |
| 1b | **P1**: merge the Barcelona session-route PR (texts and audio done); review the 6 batches and listen in the Gòtic | balthazar | before the sessions |
| 2 | Lisbon tester walks Baixa → Chiado (code `L0`) and sends the CSV | Lisbon tester | no date |
| 3 | Walk Poble Sec → Balmes again | balthazar | any time |
| 4 | More bcn batches: `rewrite-plan bcn --size 16 --max 4 --start 10` (~1,060 places left) | Claude / tools in parallel | any time |
| 5 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | any time |
| 6 | Participant sessions (D29), Barcelona and Lisbon: re-plan, recruit | balthazar | after the walk works |
## Open questions
- v3.9 picks the least-played layer first (D34). Keep it, or plain nearest-first? (balthazar)
- Lisbon: field test by a person who lives there (Balthazar, 2026-12-02), route Baixa → Chiado, no dates. Will that person also run the 5 Lisbon sessions? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)
## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
