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
| `lang` | content language: `pt`, `es`, `ca`, `en` |
| `type` | event type (below) |
| `key` | point id: `w:<lang>:<pageid>` (Wikipedia) or `o:<nodeid>` (OSM) |
| `title` | point title |
| `layer` | 0–3 |
| `src` | `wiki` or `osm` |
| `views` | 30-day pageviews (0 for OSM) |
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
| `start` | Start/continue pressed | `thresholds` (a/b/c), `radius`, `osm_no_text`, `voice` |
| `stop` | Pause pressed | — |
| `fetch` | A data source finished (or failed) | `fetch_src` (wiki/osm), `fetch_via` (live/cache), `fetch_ms`, `fetch_new`, `fetch_l0..fetch_l3`, `coverage_m`, `fetch_err` |
| `narrated` | A story started | `trigger` (auto/manual) |
| `finished` | A story played to the end | `trigger`, `ok` (1 = voice ended normally), `listen_s`, `chars` |
| `like` / `dislike` | Buttons | — |
| `skip` | Skip button | — |
| `deeper` | "Quero mais deste" (longer extract) | `trigger` |
| `layer_toggle` | Layer chip toggled | `layer`, `on` (true/false) |
| `settings` | Settings applied | `radius`, `thresholds`, `osm_no_text`, `voice` |
| `teleport` | Map tapped in simulation | — |

## Derived metrics (see `analise/analisa.py`)

Per person, then median across people, per city and layer: completion = finished ÷ narrated · skip rate · net like = (like − dislike) ÷ narrated · deeper rate · layers switched off at end.
