# Backlog

Order = current priority. Nothing here is built before the field test (`docs/field-test-plan.pt.md`) says it is worth it. Ambition: validate cheaply first (D13).
**[Fact]** = verified with a source · **[Hypothesis]** = needs validation · **[Measured]** = observed in this project.

| # | Item | Why / note | Depends on |
|---|---|---|---|
| 1 | **Hybrid conversation mode**: guide starts topics (hook + question), offers suggested questions, answers free questions | Chosen differentiator (D9, D13). See `docs/ARCHITECTURE.md` Part 2. Validate first with the Wizard of Oz, no code. | Field test |
| 2 | **City curiosity memory** + **point cards**, generated offline and verified | Barcelona v1 reviewed, Lisbon v0 drafted (`memoria/`). Includes living culture with validity dates (D14). | — |
| 3 | **Missed stories**: "passed here at 13:45" list to listen later | **[Measured]** In the Gòtic the queue drops ~9 of 10 points. From the Lore study. Cheap in the current prototype. | — |
| 4 | **Suggested questions** (3 per point, pre-generated, with ready answers) | Conversation with zero tokens and no hallucination risk. From the Lore study. | 2 |
| 5 | **Photo recognition restricted to nearby points** | **[Fact]** Camera landmark ID is common (Citypik, Dorai, Lumiro, Roam). **[Hypothesis]** Choosing among 10–20 candidates within 100 m is cheaper and more accurate on neighbourhood façades. | 2 |
| 6 | **Neural voice** (server-side TTS) | v2.1 only picks among device voices. Quality voice needs a paid service and a server to hold the key. | Server |
| 7 | **Language bridge** (stories that exist only in ca/es, translated and checked) | **[Measured]** In the Gòtic: 555 geotagged articles in Catalan, 329 in Spanish, 19 in Portuguese. | 2 |
| 8 | **Personas** (historian, local, storyteller, family guide) | Decided 2026-12-01: after the test; one voice ("local resident") during it. **[Fact]** Narrator choice exists (Pocket Tour Guide, What's That). Here it would only be a tone over the same cards. | 1, 2 |
| 9 | **Works with the app closed** (proximity notification, locked screen) | Web-app limit on iPhone: GPS and voice stop. Needs a native app. | Decision to continue |
| 10 | **Achievements per place visited** (gamification) | Idea of 2026-12-01 ("10 neighbourhood stories", "Gòtic complete"). **[Fact]** Collecting places exists (Landmark Identifier: AI Scan; TourLingo). No nagging notifications, no incentive to walk staring at the screen. Would bias the test (D11). | After the test |
| 11 | Filter "non-places" (institutions geotagged at their HQ) | Generalitat, universities, archdiocese show up as icons in Barcelona. Use Wikidata `instance of`. | Calibration |
| 12 | Lisbon memory v1: second source for OSM-only items (LIS-10, LIS-12, LIS-15); gaps (ginjinha, pastel de nata, tram 28, viewpoints) | See end of `memoria/lis.md`. | Review on 2026-12-10 |
| 14 | **City memory: the rest of the test boxes** | v3.4 covers 15 places along the Lisbon route and 27 of the 84 within 40 m of the Barcelona route. Left: 57 along the Barcelona route; 190 Lisbon and ~1,700 Barcelona places in the boxes (`tools/collect.html` lists them). Each needs a hook + one more part, in English then pt/es, and Balthazar's review. | — |
| 15 | **Like / dislike shaping what comes next** | v3.3 deliberately does not reorder the queue (it would bias the layer comparison). After the test: e.g. fewer stories of a kind the person keeps disliking. | After the test |
| 13 | **Wider OSM cache** (whole old centres of Lisbon and Barcelona, not only the two test boxes) | **[Measured]** 2026-12-01 19:50: all four public Overpass servers failed at once (D22); outside the cached boxes layer-3 plaques disappear. Run `scripts/osm_cache.py` with bigger boxes when Overpass is up, or build from a Geofabrik extract offline. | Overpass up |
