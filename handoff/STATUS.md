# STATUS

Last updated: 2026-12-06 15:10 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-06-1459_balthazar_claude_raval-gotic-addresses.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8. Second walk on v3.9 (2026-12-06, Poble Sec → Raval → lower Gòtic, 4 km, 61 stories): 51 of 61 in the device voice because the route was outside the style-2 places.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.9.1** on `main` (version in the Ajustes footer). Memory: Lisbon 203 places, Barcelona 1,732; `reviewed: false`. Hooks start with street and number when the sources give it (D37).
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2: walk, session route and (in PR) Raval + lower Gòtic, ~357 places with Kokoro audio; ~1,040 still old. Of the 61 stories of the 2026-12-06 walk, 56 now have natural voice (was 10).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/rewrite-bcn-raval` | balthazar | bcn-r016..r026 (Raval, lower Gòtic) + address tags bcn/lis (D37) + 860 MP3 | PR, merge |
## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the Raval PR; walk Poble Sec → Raval → Gòtic again and listen | balthazar | now |
| 1b | Send the Lisbon guide (github.com/balthapaixao/camadas/blob/main/docs/guia-lisboa.pt.md) to the tester | balthazar | now |
| 2 | Walk the session route (Pl. Catalunya → Born); review batches r010..r026 | balthazar | before the sessions |
| 3 | Lisbon tester walks Baixa → Chiado (code `L0`) and sends the CSV | Lisbon tester | no date |
| 4 | Address tags for the older style-2 bcn places (walk, session route), then `tts.py bcn --style 2` | any agent | any time |
| 5 | More bcn batches: `rewrite-plan bcn --size 16 --max 4 --start 27` (~1,040 places left) | Claude / tools in parallel | any time |
| 6 | **Backlog 17**: memory along Aragó → Pl. Kennedy | any agent + balthazar | any time |
| 7 | Backlog 26: share image of the walk over the city map | any agent | after the test (13/12) |
| 8 | Participant sessions (D29), Barcelona and Lisbon: re-plan, recruit | balthazar | after the walk works |
## Open questions
- Spoken address at the start of a story: too long, or better as a visible line on the card? (balthazar)
- Lisbon: field test by a person who lives there (Balthazar, 2026-12-02), route Baixa → Chiado, no dates. Will that person also run the 5 Lisbon sessions? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)
## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
