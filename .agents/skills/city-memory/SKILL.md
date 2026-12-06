---
name: city-memory
description: Format, sourcing and review rules for the Camadas city memory — curiosity files (memoria/<city>.md) and the places memory the app speaks from (memoria/places/<city>.json + <city>.hooks.json). Use when adding, editing, translating or verifying items, collecting places, or drafting a memory for a new city.
---

# City curiosity memory (`memoria/<city>.md`)

Context facts **without a fixed address** (history, architecture, names, living culture) that the guide uses to answer general questions and to start topics between points. Content is in Portuguese (pt-BR); do not translate unless asked.

## Item format (copy exactly)
```
### <CITY>-NN · <short title>
- **tipo:** história · arquitetura · nome · lenda · cultura viva
- **escopo:** city / neighbourhood / street
- **gatilho:** what the person sees in the street that can trigger it
- **fato:** 1–3 sentences; the only things the guide may state as fact
- **gancho:** 1 sentence + 1 question, local-resident tone (no question for sensitive topics)
- **fonte:** [Title](url) · [Title](url)
- **confiança:** alta (official or ≥2 independent sources) · média (single source or legend) — explain splits
- **validade:** perene · sazonal (<when>) · verificar (<what, before each session>)
- **cuidado:** (only if sensitive) how to narrate
- [ ] revisado
```

## Rules
- Every fact needs a source you actually opened. No source → no item. Never invent numbers or dates.
- Conflicting sources: use the most official one and **write the conflict down** in `confiança`.
- Legends are narrated as legends ("conta-se", "diz a lenda"). Myths worth busting are good hooks (e.g. "it isn't by Eiffel").
- Sensitive topics (war, massacres, political violence, contested national symbols): serious tone, no guessing question, no political side, attribute claims to sources.
- Living culture ages: bars, shops, opening hours, event dates → `validade: verificar`, and never name a business without a recent check.
- OSM plaque transcriptions are a valid source for *what the plaque says*, not for the history behind it; mark `média` until a second source is found.
- An agent may draft items but only a human ticks `[x] revisado`. Agents must not tick it.
- Keep a "Lacunas" (gaps) section at the end for the next version.

## Places memory (`memoria/places/`, v3.4, D25)

The app's stories inside the test areas come from here, not straight from Wikipedia.

1. **Collect** — open `tools/collect.html` (GitHub Pages or a raw.githack preview; it needs a browser, because Wikipedia is reached by CORS), pick the city. It gathers every geotagged article in the box in all source languages (Lisbon pt/en/es/ca, Barcelona ca/es/en/pt), merges them by Wikidata item, sums 30-day views across languages and sets language-independent layers. "Download JSON" saves `<city>.json`. Keep `places`, update `thresholds_total_views_30d`, `articles_per_lang`, `places_in_box`, `coverage`.
2. **Write** — for each place, read the intros in every language it has (prefer the richest), then write in **English (pivot)**: `hook` = 1–2 sentences, ≤ 200 characters; `more` = one short part, ≤ 300 characters (`scripts/memory.py` checks both). **Style (D33, Balthazar 2026-12-02): talk, do not quiz.** Write as a friend who lives here, walking beside the listener: flowing spoken sentences, one surprising fact told well. **No closing question**: the listener asks (they tap "Conta mais", later they talk to the guide). A question inside the text only when a person would really say it, rarely. The hook may end on an open thread (a statement, not a question) that `more` picks up; `more` continues the same conversation and never repeats the hook. Plain words: explain or drop jargon (modernisme, noucentisme, nave, eclectic, polychrome, ashlar…). Write for the ear: no parentheses, lists, semicolons or abbreviations; years as people say them; few names and numbers per sentence. The app says the title first, so do not open the hook with it. Only facts from the sources; legends as legends; `care` for sensitive places; `validity` for living businesses. **Address (D37):** when the sources give street and number, open the hook with them as a short spoken tag and store them in `"address"`, so the listener knows where to look, above all for places that are gone.
3. **Translate last** — from the English text to `pt` (pt-BR) and `es`, plus `title` in each language. Never translate from the source article directly.
4. **Check** — `python3 scripts/sim_check.py` (memory stories must play in both routes) and read the hooks aloud.
5. **Review** — only a human sets `"reviewed": true` at file level after reading every place.

Keys are Wikidata ids (`Q…`). A place in `<city>.json` without a hook keeps its memory layer but plays from live Wikipedia until written. Exclude events, whole cities, institutions geotagged at their HQ, and places with wrong coordinates (write why in `excluded`).
