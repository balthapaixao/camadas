# STATUS

Last updated: 2026-12-02 19:10 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1902_balthazar_claude_rewrite-bcn-r002-r005.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main` (PR #29 merged 2026-12-02). Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Tone of the conversational rewrite approved by Balthazar (2026-12-02)**. On `main`: 16 walk places in `"style": 2` with Kokoro audio (pt, en, es).
- Kokoro set up on the Mac: `.venv-tts` (Python 3.12.14), ffmpeg via brew. Claude Code can run `tts.py` there in the background.

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/rewrite-bcn` | balthazar | Rewrite batches bcn-r002..r005: 60 places rewritten, 4 skips | PR open — review, merge |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review PR `balthazar/rewrite-bcn` (sample, skips, `care` entries); merge | balthazar | now |
| 2 | `memory.py merge bcn` + `sim_check.py` on its own branch; PR | any agent | after 1 |
| 3 | `tts.py bcn --style 2` on the Mac (~360 new MP3s); push `audio/` | Claude Code on the Mac | after 2 |
| 4 | More rewrite batches from bcn-r006 (`rewrite-plan bcn --size 16 --max N`, walk first): ~1,120 bcn places left, then 203 lis | Claude / tools in parallel | after 1 |
| 5 | Walk again Poble Sec → Balmes with the rewritten stories | balthazar | after 3 |
| 6 | **Backlog 17**: memory along the rest of the walk (0 stories from Aragó to Pl. Kennedy) | any agent with internet + balthazar | after 5 |
| 7 | Participant sessions (D29: 5 + 5, fixed routes): re-plan calendar, recruit | balthazar | after the walk works |
| 8 | Clean up merged branches on GitHub | balthazar | any time |

## Open questions
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Who writes the remaining ~83 rewrite batches: Claude only, or other tools in parallel? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? Google Cloud TTS stays as the next upgrade (backlog 6). (balthazar)
- Partner GitHub handle, for branch names and checkpoints? (balthazar)
- Field-test dates; is the Lisbon trip still 2026-12-11–13? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
