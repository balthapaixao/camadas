# Event log schema (field prototype)

The prototype stores every event in `localStorage` (`camadas.log`) and exports CSV/JSON from the **Registro** dialog. The CSV is how sessions in Lisbon and Barcelona are compared, so the schema is a contract.

## Rules for anyone changing `index.html`

1. **Never reorder, rename or remove** the v1 columns below. Add new fields only by appending keys in `logEvent()`.
2. Bump `APP_VERSION` when behaviour changes, so rows from different versions can be told apart.
3. A new event `type` must be documented here in the same PR.
4. `analise/analisa.py` must still run on an old CSV and on a new one.
5. `python3 scripts/handoff.py check` verifies rule 1 automatically.

## Columns

CSV columns are the union of keys in first-seen order. Every row has the base columns; event-specific columns are empty when not applicable.

### Base columns — v1 (frozen order)

| Column | Meaning |
|---|---|
| `t` | ISO timestamp (UTC) |
| `tester` | participant code typed in Registro (e.g. `B1-n`, `L3-c`) |
| `mode` | `here` (real GPS), `lis` or `bcn` (simulation) |
| `lang` | language of screen, voice and content: `pt`, `en`, `es` (v3.2+, chosen in the top bar; `ca` only in logs before v3.2) |
| `type` | event type (below) |
| `key` | point id: `w:<lang>:<pageid>` (Wikipedia), `o:<nodeid>` (OSM) or `m:<Wikidata id>` (city memory, v3.4+) |
| `title` | point title |
| `layer` | 0–3 |
| `src` | `wiki`, `osm` or `mem` (text from `memoria/places/<city>.hooks.json`, v3.4+) |
| `views` | 30-day pageviews (0 for OSM; for `mem`, summed over every language of the article) |
| `lat`, `lon` | user position (5 decimals) |

### Base columns — added in v2 (appended)

| Column | Meaning |
|---|---|
| `app` | `APP_VERSION` |
| `session` | random id per page load |
| `city` | `lis`, `bcn` or `outra`, derived from position (within 25 km of the city centre) |
| `has_text` | 1/0, whether the point has narratable text (OSM name-only = 0) |
| `dist_m` | distance from user to point, metres |

### Event types and their extra columns

| `type` | When | Extra columns |
|---|---|---|
| `start` | Start/continue pressed | `thresholds` (a/b/c), `radius`, `osm_no_text`, `voice`, `gap_s` (v3.9: quiet seconds after each story; 20 with real GPS, 20 ÷ simulation speed in simulation) |
| `stop` | Pause pressed | — |
| `fetch` | A data source finished (or failed) | `fetch_src` (wiki/osm), `fetch_via` (live/cache), `fetch_ms`, `fetch_new`, `fetch_l0..fetch_l3`, `coverage_m`, `fetch_err` |
| `narrated` | A story started. From v3 this is the **short hook** only (2 sentences, ≤ 260 characters) | `trigger` (auto/manual; `missed` = played from the missed list, v3.6), `cue` (1 on the first wiki story of a session, when the voice adds "Quer mais? Toque em Conta mais."; v3), `queue_n` (v3.9, auto only: stories waiting in the queue when this one was picked) |
| `finished` | A story (or a "Conta mais" part) played to the end | `trigger`, `ok` (1 = voice ended normally), `listen_s`, `chars` (from v3: characters actually spoken in that turn), `part` (v3.8: set when it closes a "Conta mais" part; 0 = the "nothing more" phrase) |
| `like` / `dislike` | Buttons | — |
| `skip` | Skip button. v3.6: also logged with `trigger` = `replaced` when "Ouvir agora" (map or missed list) cuts the story that was playing | `trigger` (only `replaced`) |
| `missed` | v3.6: a queued story was dropped because the person walked away before it played (backlog 3). Once per story; `dist_m` is the distance when it was dropped | — |
| `deeper` | "Conta mais" (v3; "Quero mais deste" before). v3: plays the next short part (≤ 320 characters); v2: re-read a longer extract | `trigger`, `part` (1, 2, … per story; v3) |
| `layer_toggle` | A layer switched on or off. v3–v3.7: the depth control could switch several at once (one event per layer); v3.8: one tap, one layer (D31) | `layer`, `on` (true/false) |
| `hidden` / `visible` | v3.8: during a walk, the app left the screen / came back (browser in the background gets no GPS) | `away_s` on `visible` (seconds away) |
| `dwell` | v3.9 (D34): the person stood still near the story (all GPS fixes of the last ≥ 8 s within 6 m of each other, ≤ 40 m from the story) while it played or up to 30 s after it ended. Once per story; **logged only, nothing changes in the app** | `dwell_s` (seconds still), `phase` (`playing` / `after`) |
| `welcome` | v3.9 (D35): the welcome screen was closed | `action` (`start` = "Começar passeio" there; `later` = "Ver o mapa antes") |
| `summary` | v3.9 (D35): "Ver seu passeio" opened the walk summary | `walk_m` (metres walked since the city was chosen, jumps > 200 m left out), `run_s` (seconds walking, pauses left out), `stories` (distinct stories heard) |
| `settings` | Settings applied | `radius`, `thresholds`, `osm_no_text`, `voice` |
| `teleport` | Map tapped in simulation | — |

## Derived metrics (see `analise/analisa.py`)

Per person, then median across people, per city and layer: completion = finished ÷ narrated · skip rate · net like = (like − dislike) ÷ narrated · deeper rate · layers switched off at end.

## Comparing versions

Filter by `app`. In **v3** a `narrated` story is a short hook and depth comes from repeated `deeper` (one per "Conta mais" tap); in v2 `narrated` read up to 4 sentences and `deeper` re-read 10. So completion and `chars` are not comparable across v2 and v3: compare cities and layers within one version.

### v3.3–v3.4 notes
- `like` / `dislike` (v3.3): one per story (a second tap on the same button logs nothing). A `dislike` on the story that is playing stops it and plays the next; count it as an end, like `skip`.
- `mem` stories (v3.4): `narrated` is the written hook; the first `deeper` plays the written second part (`part` = 1); further taps say there is nothing more and are still logged as `deeper` without `part`. Layers of `mem` stories come from the city memory (summed views across languages), not from the per-language thresholds.

### v3.6 notes
- `missed`: count per layer to measure how much the queue loses while walking (**[Measured]** before v3.6, in the Gòtic, ~9 of 10 points). A missed story played later from the list logs `narrated` with `trigger` = `missed`, and leaves the list.
- `skip` with `trigger` = `replaced` is not a "Pular" tap: filter it out when you compute the skip rate, if you want only explicit skips. Before v3.6 those cuts were not logged at all.

### v3.7 notes
- `narrated` and `deeper` carry `tts`: `kokoro` when a pre-generated natural-voice file plays, `device` when the phone's own voice speaks (no file yet, text changed since generation, or the setting is off). If a file fails to load, that part falls back to the device voice and the event keeps `kokoro`.

### v3.8 notes
- Layers are independent again (D31): the last `layer_toggle` per layer gives the set that was on at the end; sets with gaps ({2,3}) are now possible.
- `finished` after a `deeper` is the end of a "Conta mais" part, not of the story; completion counts only a `finished` whose previous event for that story was `narrated` (`analisa.py` does this, also for older CSVs).
- `hidden` / `visible`: sum `away_s` per session to see how much of a walk ran without GPS.


### v3.9 notes (D34, D35)
- **Pacing changed:** 20 s of quiet after a story ends (was 0.8 s), and the next story is the one from the **least-played layer** in the queue (ties: nearest), not icons first. So in dense areas fewer stories play and more go to `missed`, spread across layers. Rates per layer are comparable within v3.9 only; do not mix v3.8 and v3.9 rows (the pilot CSV is v3.8).
- "Pular" and "Não curti" still play the next story at once (the person asked to move on); only a story that ends by itself starts the quiet gap.
- `missed` per layer is now meaningful for H3: with icons-first, it was almost all layer 3 (UX study §2.2).
- `dwell` ÷ `narrated` per layer is printed by `analisa.py` ("parou_perto"); it is a hint of interest that needs no tap. GPS jitter at walking pace can hide a stop or invent one; read it with the session notes.
