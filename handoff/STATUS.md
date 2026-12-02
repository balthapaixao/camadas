# STATUS

Last updated: 2026-12-02 11:35 UTC · by balthazar via Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1125_balthazar_claude_pilot-fixes.md`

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
| `balthazar/field-fixes` | balthazar | v3.8: places on opening (box edge, empty search), independent layers (D31), background logged, analysis fix, pilot CSV | PR open — review, merge, walk again |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the v3.8 PR; walk again: stories listed on opening, layers switch alone | balthazar | now |
| 2 | Listen to the audio samples, pick a codec, say which phone/browser | balthazar | now |
| 3 | Decide: audio in this repo or a separate `camadas-audio` repo (same github.io origin); rewrite hooks (backlog 16) before generating? generate on the Mac or here? | balthazar | with 2 |
| 4 | Switch `scripts/tts.py` + app to the chosen format; generate the **whole memory in pt, en, es** (~23.7 h of speech; ~150–340 MB by codec, backlog 6) | any agent | after 2–3 |
| 5 | **Backlog 17**: memory along the rest of the walk (0 stories from Aragó to Pl. Kennedy) | any agent with internet + balthazar | after 1 |
| 6 | Participant sessions (D29: 5 + 5, fixed routes): re-plan calendar, recruit | balthazar | after the walk works |
| 7 | Clean up merged branches on GitHub | balthazar | any time |

## Open questions
- Codec, audio repo layout, order of rewrite vs generation (items 2–3 above). (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? Google Cloud TTS stays as the next upgrade (backlog 6). (balthazar)
- English pivot rewrite vs closer to the source wording — decide with backlog 16. (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items.
