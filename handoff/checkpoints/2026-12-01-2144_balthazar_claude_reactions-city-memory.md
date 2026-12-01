---
date_utc: 2026-12-01 21:44
author: balthazar
tool: Claude Opus 5.5
branch: balthazar/reactions-city-memory
base_commit: 81ee0a9
head_commit: 81ee0a9
---

# Reactions that act, and a central city memory for all languages

## Goal
Balthazar (22:41), after PR #4 was merged: (1) Barcelona without Catalan and (2) layers sinking in a foreign language — "gather as much as you can, centralise it in the memories, take the text from those memories, not straight from the sites, and translate only at the very end"; (3) like/dislike buttons have no function. Asked and answered: Claude writes (no API key), English pivot, test areas first.

## Done
- **v3.5 (23:18, Balthazar: silent outside the memory):** only memory places play; live Wikipedia/OSM behind a testing switch in Ajustes; status says there are no stories in the memory here. sim_check covers both (D26).
- **Parallel memory writing (Balthazar asked how to parallelise with Cursor and other AIs):** `scripts/memory.py` (collect · plan · sources · check · merge · status, stdlib), skill `memory-batch`, `handoff.py check` runs the memory check; app ignores `skip` entries. Tested offline with a mocked Wikipedia (collect → plan → sources → write → check → merge) (D27).
- **v3.3** like/dislike act: pressed state (✓) per story, confirmation, vibration; one event per story; "Não curti" on the playing story stops it. Queue order untouched (D24).
- **tools/collect.html**: collects every geotagged Wikipedia article in a test box in all source languages, merges by Wikidata, sums 30-day views, sets per-city layers from the sum, measures distance to the simulated route; download as JSON. Filters events, whole cities/countries, metro lines.
- **memoria/places/** (new): `lis.json` (15 places along the route, box totals) + `lis.hooks.json` (15 places); `bcn.json` (28 of 84 places within 40 m) + `bcn.hooks.json` (27; Casa Gayolà folded into the Hidroelèctrica text). English hook + more, translated to pt-BR and es, sources and confidence per place; Aljube and Fossar de les Moreres with care notes; Cereria Subirà with a validity note. Not reviewed.
- **v3.4** app: QIDs from live Wikipedia; `withMemory()` replaces/adds memory places inside the test boxes; memory places play from the hooks in pt/en/es with the memory layer; "Conta mais" plays the written second part; source line "Memória da cidade…"; cue adapted when the hook already ends with a question.
- `sim_check.py`: requires memory stories in both routes, counts dislikes as ends, allows a hook cut by "Conta mais".
- Docs: D24, D25; EVENT-LOG (`mem`, `m:Q…`, reactions); city-memory skill (places memory procedure); BACKLOG 14–15; README; ARCHITECTURE.

## Decisions
- D24 — reactions act, no queue reordering during the test.
- D25 — central city memory, English pivot, translation last; Claude writes; test areas first.
- D26 — silent outside the memory.
- D27 — memory written in parallel batches by any tool.

## State after this session
- Branch `balthazar/reactions-city-memory`, PR open. Pages serves v3.2 until merge.
- [Measured] `python3 scripts/sim_check.py --leaflet <dir>`: OK, Lisbon and Barcelona, light and dark; 3 of 7 stories per run from the memory (mocked Wikipedia has no QIDs, so memory places are added by distance).
- [Measured] Branch preview with live Wikipedia (375 × 812): Barcelona in Portuguese, 6 of 6 stories from the memory (Catalan-only places included: Fonte de Santa Anna, Cruzeiro de Santa Anna, Antiga Hidroelèctrica); Lisbon in Spanish, 5 icons from the memory (0 in v3.2).
- [Measured] Collection on 2026-12-01: Lisbon box 205 places (pt 103, en 113, es 65, ca 30 articles); Barcelona box 1,732 places (ca 1,536, es 407, en 166, pt 19). Thresholds on summed views: Lisbon 1827/1210/146, Barcelona 1062/163/25.

## Next steps
0. To start parallel work: on your Mac terminal, `python3 scripts/memory.py collect bcn && python3 scripts/memory.py collect lis && python3 scripts/memory.py plan bcn && python3 scripts/memory.py plan lis`, commit in one PR; then assign batches to tools ("Cursor: bcn-001..003, use skill memory-batch") (balthazar).
1. Review the 42 texts in `memoria/places/*.hooks.json` (facts, tone, translations); set `"reviewed": true` per file when done (balthazar).
2. Merge the PR; listen on the phone in all three languages (balthazar).
3. Write the remaining 57 places along the Barcelona route, then the rest of both boxes (any agent, following the city-memory skill; backlog 14).
4. Run `tools/collect.html` → "Download JSON" for both cities and keep the full place lists in `memoria/places/` (so every place in the boxes gets the memory layer, even before it has text) (balthazar or any agent with a browser).
5. Thresholds outside the boxes still per language (D23) — revisit when the memory grows beyond the test areas.

## Open questions
- Batch size 20 and order (nearest to the route first): right? (balthazar)
- Is the English pivot + Claude-written text the right quality bar, or do you want the original sentences kept closer to the sources? (balthazar, after reviewing)
- Outside the test areas, should the app stay silent instead of reading live Wikipedia? (balthazar)
- Thresholds per city and language outside the boxes? (balthazar)

## How to verify
- `python3 scripts/handoff.py check` → OK; `python3 scripts/sim_check.py --shots shots` → OK.
- Phone: https://raw.githack.com/balthapaixao/camadas/balthazar/reactions-city-memory/index.html → PT → "Simular Barcelona" → "Começar passeio": the source line says "Memória da cidade…"; Catalan-only places (e.g. Fonte de Santa Anna) play in Portuguese. Switch to ES and "Simular Lisboa": Praça do Comércio is an icon.
- Tap "Gostei": ✓ on the button and a confirmation; tap "Não curti" while a story plays: it stops and the next one starts.
- CSV: `src` = `mem` and `key` = `m:Q…` for memory stories; `app` = `v3.4-2026-12-01`.

## Notes for the next agent
- Never write a hook from memory of your own: open the intros (tools/collect.html exposes `intro(lang,title,n)` in the browser console) and keep only what they say.
- `withMemory()` runs only inside `OSM_CACHE_BOXES`; keep `tools/collect.html` boxes and routes in step with `index.html`.
- Wikipedia is reachable only from a browser here (CORS); `curl` from the workspace or the Mac VM fails.

## Commits in this session
- `47a1981` v3.4: city memory for the test areas — stories come from memoria/places, not straight from Wikipedia
- `8f351c4` collect.html: longer back-off for busy Wikipedia search; drop untyped cities, countries and events by title
- `ecdd303` collect.html: follow pageviews continuation; leave events out of the places memory
- `7c97ff2` Add tools/collect.html: gather a city's Wikipedia places in all languages into one memory
- `369eccf` v3.3: like and dislike act — pressed state, confirmation, dislike stops the playing story
- (this commit) docs, D24–D25, checkpoint, STATUS

## Files changed
- A tools/collect.html
- A memoria/places/{lis,bcn}.json, memoria/places/{lis,bcn}.hooks.json
- M index.html (v3.3, v3.4), scripts/sim_check.py
- M .agents/skills/city-memory/SKILL.md (+ mirrors)
- M docs/DECISIONS.md, docs/EVENT-LOG.md, docs/BACKLOG.md, docs/ARCHITECTURE.md, README.md, handoff/STATUS.md
