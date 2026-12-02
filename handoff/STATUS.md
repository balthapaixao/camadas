# STATUS

Last updated: 2026-12-02 14:50 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1125_balthazar_claude_pilot-fixes.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). **First pilot walk done** (2026-12-02, CSV in `dados/`); findings and fixes in D31.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.7** on `main` (natural voice, PR #27). Memory: Lisbon 144 places with text, Barcelona 1,204; `reviewed: false`.
- [Measured] pilot: 6 stories, all heard to the end; every story opened by hand got two "Conta mais"; 2 of 6 had Kokoro audio (the rest were 200–270 m off the straight line the audio was generated along).
- Known limit: a web app gets no GPS in the background (12 min lost in the pilot). v3.8 logs it (`hidden` / `visible`).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/field-fixes` | balthazar | v3.8 pilot fixes (D31); audio MP3 16k in movable `audio/` (D32); conversational rewrite pipeline + bcn-r001 rewritten and voiced (D33) | PR #29 — review tone, merge, walk again |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Read or hear the 16 rewritten walk stories (`"style": 2`); approve the tone | balthazar | now |
| 2 | Merge PR #29; walk again: stories listed on opening, layers switch alone, natural voice on Ronda de Sant Antoni | balthazar | after 1 |
| 3 | Rewrite batches for the rest (`memory.py rewrite-plan`, skill `memory-batch` → "Rewrite batches"): 1,188 bcn + 144 lis places, ~83 batches of 16; walk first | Claude / tools in parallel | after 1 |
| 4 | After each merged wave: `scripts/tts.py <city> --style 2` in the Mac Terminal (`audio/README.md`), push the audio | balthazar | after 3 |
| 5 | **Backlog 17**: memory along the rest of the walk (0 stories from Aragó to Pl. Kennedy) | any agent with internet + balthazar | after 2 |
| 6 | Participant sessions (D29: 5 + 5, fixed routes): re-plan calendar, recruit | balthazar | after the walk works |
| 7 | Clean up merged branches on GitHub | balthazar | any time |

## Open questions
- Who writes the ~83 rewrite batches: Claude in later sessions, or other tools in parallel? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? Google Cloud TTS stays as the next upgrade (backlog 6). (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16. (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items.
