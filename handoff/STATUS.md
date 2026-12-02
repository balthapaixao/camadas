# STATUS

Last updated: 2026-12-02 20:45 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-2045_balthazar_claude_audio-bcn.md`
Last updated: 2026-12-02 19:10 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1902_balthazar_claude_rewrite-bcn-r002-r005.md`
Last updated: 2026-12-02 19:45 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1937_balthazar_claude_rewrite-lis-all.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main`. Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 60 more on `balthazar/audio-bcn`. Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main`. Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 60 more on `balthazar/audio-bcn`. Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/audio-bcn` | balthazar | bcn-r002..r005 merged into `bcn.hooks.json` + 360 MP3s | PR, merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Merge the `audio-bcn` PR; walk Poble Sec → Balmes again | balthazar | now |
| 2 | Before Lisbon: check the `validity` places (Glória funicular, Time Out, A Brasileira, Hot Clube, theatres) | balthazar | before the trip |
| 3 | More bcn rewrite batches from bcn-r006 (~1,120 places left), then merge + `tts.py bcn --style 2` | Claude / tools in parallel | after 1 |
| 4 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | after 1 |
| 5 | Participant sessions (D29): re-plan calendar, recruit | balthazar | after the walk works |
| 6 | Install Playwright on the Mac so `sim_check.py` can run | balthazar | any time |

## Open questions
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Who writes the remaining ~83 rewrite batches: Claude only, or other tools in parallel? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? Google Cloud TTS stays as the next upgrade (backlog 6). (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)
| 1 | Review and merge PR #30 (bcn) and the Lisbon rewrite PR | balthazar | now |
| 2 | Merge the `audio-lis` PR (rerun `tts.py lis --style 2` first if texts changed in review) | balthazar | after 1 |
| 3 | `memory.py merge bcn` + `tts.py bcn --style 2` on its own branch | Claude Code on the Mac | after 1 |
| 4 | Before Lisbon: check the `validity` places (Glória funicular, Time Out, A Brasileira, Hot Clube, theatres) | balthazar | before the trip |
| 5 | More bcn rewrite batches from bcn-r006 (~1,120 places left) | Claude / tools in parallel | after 1 |
| 6 | Walk again Poble Sec → Balmes with the rewritten stories | balthazar | after 3 |
| 7 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | after 6 |
| 8 | Participant sessions (D29): re-plan calendar, recruit | balthazar | after the walk works |

## Open questions
- Lisbon trip dates: still 2026-12-11–13? (balthazar)
- Glória funicular: keep the 2025 accident in `more`, or stay silent until service status is known? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Who writes the remaining bcn rewrite batches (~70): Claude only, or other tools in parallel? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
