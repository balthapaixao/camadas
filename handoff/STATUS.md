# STATUS

Last updated: 2026-12-02 21:30 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-2130_balthazar_claude_rewrite-bcn-r006-r009.md`
Last updated: 2026-12-02 19:10 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1902_balthazar_claude_rewrite-bcn-r002-r005.md`
Last updated: 2026-12-02 19:45 UTC · by balthazar via Claude Code + Claude Opus 5.5 · checkpoint `handoff/checkpoints/2026-12-02-1937_balthazar_claude_rewrite-lis-all.md`

One page. Rewrite (do not append) at the end of every session.

## Phase
Field prototype + field test. The app speaks only from the city memory (D26), so memory coverage = product. Barcelona: Balthazar's own walk Poble Sec → Balmes first (D28), then the participant sessions as planned (D29). First pilot walk done (2026-12-02); fixes in D31, shipped in v3.8.

## Live
- App: https://balthapaixao.github.io/camadas/ — **v3.8** on `main`. Memory: Lisbon 203 places with text, Barcelona 1,732; `reviewed: false`.
- **Lisbon complete in style 2**: all 144 places with text, Kokoro audio in pt, en and es (PRs #31, #32).
- Barcelona style 2 on `main`: 16 walk places with audio; 76 walk places in style 2 with audio (PR #33). Kokoro runs on the Mac (`.venv-tts`, Python 3.12.14).

## In progress (branches / PRs)
| Branch | Owner | What | State |
|---|---|---|---|
| `balthazar/rewrite-bcn-2` | balthazar | bcn-r006..r009: 63 places rewritten, 1 skip; `rewrite-plan --start` | PR, review |

## Next actions
| # | What | Owner | When |
|---|---|---|---|
| 1 | Review and merge PR `rewrite-bcn-2` | balthazar | now |
| 2 | `memory.py merge bcn` + `tts.py bcn --style 2` + `sim_check.py`, own branch | Claude Code on the Mac | after 1 |
| 3 | Walk Poble Sec → Balmes again | balthazar | any time |
| 4 | More bcn batches: `rewrite-plan bcn --size 16 --max 4 --start 10` (~1,060 places left) | Claude / tools in parallel | after 1 |
| 5 | **Backlog 17**: memory along the rest of the walk (Aragó → Pl. Kennedy) | any agent + balthazar | any time |
| 6 | Participant sessions (D29): re-plan calendar, recruit | balthazar | after the walk works |

## Open questions
- How is Lisbon tested in the field, now that there is no trip? Simulation only, or a participant there? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)

## Open questions
- How is Lisbon tested in the field, now that there is no trip? Simulation only, or a participant there? (balthazar)
- Description-only houses: always `skip`, or one line about what to look at? (balthazar)
- Voices: Dora (f) or Alex (m) for pt/es; Heart (US) or Emma (UK) for en? (balthazar)
- Partner GitHub handle? (balthazar)

## Do not
- Push to `main` directly. Change the CSV column order. Run `memory.py merge` in parallel. Tick `reviewed` as an agent. Write memory text without its `sources/` file. Edit `memoria/places/*.hooks.json` without rerunning `scripts/tts.py`. Hard-code UI text outside `I18N`. Run the two cities on different app versions. Renumber backlog items. Generate audio for places without `"style": 2` (D33).
