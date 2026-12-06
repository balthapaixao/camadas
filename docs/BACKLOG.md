# Backlog

Nothing here is built before the field test (`docs/field-test-plan.pt.md`) says it is worth it, except what the test itself needs. Ambition: validate cheaply first (D13).
**[Fact]** = verified with a source · **[Hypothesis]** = needs validation · **[Measured]** = observed in this project.

**Numbers are fixed IDs, not priority.** Other files cite them ("backlog 16"); never renumber. New items take the next free number (next: 26). Priority is the section and the order inside it.

## Before the field test (the test needs these)

| # | Item | Why / note | Depends on |
|---|---|---|---|
| 17 | **Memory and OSM cache along Balthazar's daily walk** (metro Poble Sec → end of Carrer de Balmes, by his usual way, D28) | **[Measured]** 2026-12-02: places with text within 60 m of Balmes: 15 from Pelai to Aragó, **0 from Aragó to Pl. Kennedy (2.6 km)**. With D26 the app is silent there. Stopgap for the first walks: the live switch in Ajustes (D26). Do: extend the `bcn` area in the four places that must agree (`index.html` `OSM_CACHE_BOXES`, `scripts/memory.py`, `scripts/osm_cache.py`, `tools/collect.html`), `memory.py collect bcn`, `plan`, new batches (skill `memory-batch`), `merge`, `osm_cache.py`. Hint: the path is not fixed, so cover a band (~300 m) around Balmes, not a line; a box from 41.374 to 41.411 and 2.136 to 2.192 takes in most of the Eixample and Sant Gervasi (thousands of places). The `lat`/`lon` of the CSV from the first walk show the real path. | Internet (Wikipedia, Overpass) |
| 16 | **Memory rewrite: questions and jargon** — now for the whole memory (D33); `memory.py rewrite-plan`, batches `<city>-rNNN`; bcn-r001 (walk) done 2026-12-02 | **[Measured]** in the Cursor batches: 1,245 of 1,306 hooks end with a question; common openings "Who designed the…" (38), "Who was the…" (35), "When did/was…" (~93), "Who drew the…" (21): a walker cannot guess an architect or a year. 135 texts use jargon ("master builder", "emphyteusis", heritage categories). Facts checked in a sample matched the sources. Fix: questions you can guess or observe on the spot (what you see, why, what it was), no jargon, same facts, checked against `memoria/places/sources/`. Parallel batches (skill `memory-batch`, with a rewrite note). Then a human sets `reviewed`. The rest of the memory waits for the test result. | 17 for the new stretch |
| 12 | **Lisbon memory v1**: second source for OSM-only items (LIS-10, LIS-12, LIS-15); gaps (ginjinha, pastel de nata, tram 28, viewpoints) | See end of `memoria/lis.md`. | Review on 2026-12-10 |
| 11 | **Filter "non-places"** (institutions geotagged at their HQ) | Generalitat, universities, archdiocese show up as icons in Barcelona. Use Wikidata `instance of`. | Calibration |

## After the field test (only if the test says so)

| # | Item | Why / note | Depends on |
|---|---|---|---|
| 1 | **Hybrid conversation mode**: guide starts topics (hook + question), offers suggested questions, answers free questions | Chosen differentiator (D9, D13). See `docs/ARCHITECTURE.md` Part 2. Validate first with the Wizard of Oz, no code. | Field test |
| 4 | **Suggested questions** (3 per point, pre-generated, with ready answers) | Conversation with zero tokens and no hallucination risk. From the Lore study. | 1 |
| 6 | **Neural voice** — ~~device voices only~~ **v3.7: Kokoro pre-generated (D30)**. Next improvement, noted by Balthazar 2026-12-02: **Google Cloud TTS** as a higher-quality option for the same pipeline (`scripts/tts.py` with a second engine; key only on the machine that generates, never in the app). Prices read 2026-12-02 (cloud.google.com/text-to-speech/pricing): Neural2 $16 and Chirp 3 HD $30 per million characters, first million each month free; the whole memory is 1.15 M characters (pt+en+es). Compare a blind sample against Kokoro before switching. Also: a pt-PT voice for Lisbon (Kokoro has Brazilian Portuguese only). **Full memory, three languages, kept in GitHub (Balthazar, 2026-12-02, after the pilot).** [Measured] 2026-12-02 in the Claude workspace: the memory is 1.24 M characters (pt 411 k, en 404 k, es 423 k) ≈ 23.7 h of speech at 14.5 characters/s; on 6 Kokoro samples (141 s), size per second of speech: MP3 32 kb/s (today) 4.0 KB → ~340 MB for all; MP3 24 kb/s 3.0 KB → ~260 MB; Opus 16 kb/s in WebM 2.3 KB → ~200 MB; Opus 12 kb/s 1.8 KB → ~150 MB; trimming silence saves ~1 %. Generation ran at 0.8× real time on 2 CPUs (~19 h for everything). [Fact] GitHub Pages: published site ≤ 1 GB, source repo recommended ≤ 1 GB (docs.github.com/pages/getting-started-with-github-pages/github-pages-limits). [Fact] WebM Opus plays in `<audio>` on iOS from Safari 17.4 (bugs.webkit.org/show_bug.cgi?id=238546); older iPhones would fall back to the device voice. Decided in D32: MP3 16 kb/s, this repo (`audio/`, movable), generated on the Mac after the rewrite (D33). | After the field test |
| 15 | **Like / dislike shaping what comes next** | v3.3 deliberately does not reorder the queue (it would bias the layer comparison). After the test: e.g. fewer stories of a kind the person keeps disliking. | Test result |
| 7 | **Language bridge** (stories that exist only in ca/es, translated and checked) | **[Measured]** In the Gòtic: 555 geotagged articles in Catalan, 329 in Spanish, 19 in Portuguese. Partly covered by the city memory (D25), which is written from all languages. | — |
| 5 | **Photo recognition restricted to nearby points** | **[Fact]** Camera landmark ID is common (Citypik, Dorai, Lumiro, Roam). **[Hypothesis]** Choosing among 10–20 candidates within 100 m is cheaper and more accurate on neighbourhood façades. | Memory |
| 8 | **Personas** (historian, local, storyteller, family guide) | Decided 2026-12-01: after the test; one voice ("local resident") during it. **[Fact]** Narrator choice exists (Pocket Tour Guide, What's That). Here only a tone over the same cards. | 1 |
| 9 | **Works with the app closed** (proximity notification, locked screen) | Web-app limit on iPhone: GPS and voice stop. Needs a native app. | Decision to continue |
| 10 | **Achievements per place visited** (gamification) | Idea of 2026-12-01 ("10 neighbourhood stories", "Gòtic complete"). **[Fact]** Collecting places exists (Landmark Identifier: AI Scan; TourLingo). No nagging notifications, no incentive to walk staring at the screen. Would bias the test (D11). | Test result |

## Proposed by the UX study of 2026-12-03 (not decided)

Details, evidence and sources in `docs/UX-STUDY-2026-12.md` (P = proposal number there). Balthazar decides; nothing here is built yet.

| # | Item | Why / note | When (proposed) |
|---|---|---|---|
| 18 | **Pacing rule** (P2) — **done in v3.9 (D34/D35)**: minimum quiet time and distance between stories; pick among active layers instead of icons first | **[Measured, simulation]** Barcelona session route: guide speaking ~65 % of the walk, 58 stories in 16 min, the 5 dropped all layer 3; Lisbon ~19 %. Biases H3. | Before the participant sessions; calibrate once, freeze |
| 19 | **Log `dwell`** (P3) — **done in v3.9 (D34/D35)**: standing still after a hook; later, dwell = "Conta mais" | **[Measured]** pilot: 5 "Conta mais" taps on the 3 stories heard phone in hand, 0 on the 3 after the background gap. | Logging before the sessions; behaviour after |
| 20 | **Welcome screen** (P5) — **done in v3.9 (D34/D35)**: one screen, three lines, one "Começar" that asks location and unlocks audio | First screen explains nothing; the Lisbon tester needs `docs/guia-lisboa.pt.md`. | Before the Lisbon tester if possible |
| 21 | **"Seu passeio" summary** (P9) — **done in v3.9 (D34/D35)**: route, stories per layer, deepest one, missed ones to hear at home | Recall aid after the free-recall question in the sessions; product loop. | Before the sessions if time, else after |
| 22 | **Layer earcons + lock-screen artwork** (P4, P8): a short tone per layer, pitch down with depth; gauge image as Media Session artwork; seek back | Layers are only visible today; audio is the product. | After the test |
| 23 | **Player: progress ring, "A seguir", "Repetir 10 s"** (P6) | No sense of length, of what comes next, no replay in street noise. | After the test |
| 24 | **Quieter basemap, focus on the playing story** (P7) | OSM POI icons compete with 529 story dots near Pl. Catalunya. | After the test |
| 25 | **"O que é isso à frente?"** (P10): name the next 1–3 stories in the walking direction, pick one | Interactivity without free-form AI (Soundscape "Ahead of Me"). | After the test |
| 26 | **Share image of the walk**: the route drawn over the city map (like running apps), with stories per layer and the story that interested you most | Balthazar 2026-12-06, after using "Ver seu passeio": liked the per-layer split and the "most interesting story"; Share today sends text only. Needs map tiles drawn to a canvas (check tile CORS and attribution). | After the test |

## When there is a reason

| # | Item | Why / note | Depends on |
|---|---|---|---|
| 13 | **Wider OSM cache** (whole old centres, not only the test areas) | **[Measured]** 2026-12-01 19:50: all four public Overpass servers failed at once (D22). Only matters with the live switch on (D26); the test route is item 17. Run `scripts/osm_cache.py` with bigger boxes when Overpass is up, or build from a Geofabrik extract offline. | Overpass up |

## Done

| # | Item | When |
|---|---|---|
| 3 | **Missed stories**: stories dropped from the queue go to a list ("Passou aqui às 13:45.") with "Ouvir agora". Logged as `missed` (docs/EVENT-LOG.md). **[Measured]** before: in the Gòtic the queue dropped ~9 of 10 points. | v3.6, 2026-12-02 |
| 14 | **City memory for the test areas**: 96 batches (Cursor) merged into `memoria/places/*.hooks.json`: Lisbon 144 places with text + 59 skipped, Barcelona 1,204 + 528 skipped. Review: item 16. | 2026-12-02 |
| 2 | **City curiosity memory + point cards**, generated offline and verified: `memoria/<city>.md` (Barcelona v1 reviewed, Lisbon v0) and the places memory (D25–D27). Living culture with validity dates (D14). | 2026-12-01/02 |
