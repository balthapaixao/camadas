# Architecture

Two parts: (1) **what exists today** — the field prototype and repo layout; (2) **the proposed product** — a hybrid conversational guide with micro-agents. Part 2 is a proposal; nothing in it is built. Build only if the Wizard-of-Oz field test says people prefer conversation to narration (see `docs/field-test-plan.pt.md` §6a, `docs/DECISIONS.md` D9, D13).

---

## Part 1 — What exists today

### Repository layout

```
AGENTS.md                  rules for every AI agent and human (read this first)
CLAUDE.md                  imports AGENTS.md for Claude Code
.gemini/settings.json      makes Gemini CLI read AGENTS.md
.github/copilot-instructions.md   pointer to AGENTS.md for older Copilot setups
.github/workflows/handoff-check.yml   read-only PR check (runs scripts/handoff.py check)
.agents/skills/            canonical agent skills (SKILL.md, open Agent Skills format)
.claude/skills/            mirror of .agents/skills (generated: scripts/handoff.py sync-skills)
.github/skills/            mirror of .agents/skills (generated)
handoff/STATUS.md          current state, one page, always up to date
handoff/checkpoints/       one immutable note per work session (template inside)
docs/DECISIONS.md          append-only decisions log
docs/ARCHITECTURE.md       this file
docs/BACKLOG.md            prioritised ideas
docs/EVENT-LOG.md          CSV event schema of the prototype
docs/field-test-plan.pt.md 2-week field test (Portuguese; used live in sessions)
index.html                 the whole field prototype (single file, served by GitHub Pages)
osm/{lis,bcn}.json         static OSM cache for the test areas (generated)
memoria/{bcn,lis}.md       city curiosity memory (Portuguese content)
scripts/osm_cache.py       regenerates osm/*.json (run locally; Overpass is flaky)
scripts/handoff.py         session start/checkpoint/check/sync-skills (stdlib only)
analise/analisa.py         analyses exported CSVs against the test criteria
```

### Field prototype (`index.html`, v3.0)

- Single HTML file, no build step, no server, no API keys. Leaflet map, Web Speech API voice.
- **Data:** Wikipedia (`list=geosearch` → `prop=pageviews|description` in batches) and OpenStreetMap (static cache inside test areas, live Overpass with 3 mirrors outside).
- **Layers:** 0 Icons · 1 Known · 2 City · 3 Neighbourhood, computed from 30-day pageviews per language (thresholds in Settings; D3). OSM landmarks are layer 3.
- **Trigger:** 35 m radius (70 m for icons); queue ordered by layer then distance; items left behind are dropped.
- **Event log:** every action is stored locally and exported as CSV/JSON. Schema in `docs/EVENT-LOG.md`. **Column order of v1 must never change**; new columns are appended.
- **UI (v3):** pastel strata design (skill `camadas-ui`), grey map, four independent layer buttons under the top bar (D31; v3–v3.7 used a depth control), player with gauge; stories start with a 2-sentence hook and "Conta mais" adds one short part per tap. Findings: `docs/UX-REVIEW.md`.
- **City memory (v3.4, D25):** `tools/collect.html` → `memoria/places/<city>.json` (all languages, merged by Wikidata, layers from summed views) → `<city>.hooks.json` (English text, translated to pt/es). Inside the test boxes the app merges it with live Wikipedia (`withMemory()` in `index.html`); memory places play in any language.
- **Automated check:** `scripts/sim_check.py` (Playwright, skill `webapp-testing`) walks both simulated routes in light and dark with Wikipedia mocked.
- **Deploy:** merge to `main` → GitHub Pages publishes `https://balthapaixao.github.io/camadas/` within minutes.

---

## Part 2 — Proposed product: hybrid guide with micro-agents (not built)

### Experience (D13)

- **The guide takes the initiative:** one-sentence hook + one question, choosing few good stories. Example: "This plaque is from 1686 and orders carriages to back up. Why do you think Lisbon needed that?"
- **Offers, doesn't dump:** after the hook, three suggested follow-up questions. Long explanations only on request.
- **Answers anything** the person asks, by voice.
- **Never invents as fact.** Answer order: (1) point card → (2) city curiosity memory → (3) model's general knowledge, **said as such** ("that's not in my verified sources, but generally…").

**[Fact, 2026-12-01]** Competitors that "talk" narrate and answer when *you* ask (Guidude, Matzu, Dorai, Audiala, Wexplo, Storia). Photo ID exists (Dorai, Lumiro, Citypik). Narrator choice exists (Pocket Tour Guide, What's That). None of the pages read says the guide asks questions, or separates verified from general knowledge.

**Moat (honest):** conversation style is copyable with a prompt. Not copyable in a weekend: verified per-point fact cards, the per-city curiosity memory, the ranking of which story to tell, and vision restricted to nearby points.

### Two knowledge bases per city ("city skill")

| Base | What | Example | Used for |
|---|---|---|---|
| **Point cards** | 5–10 atomic facts per place with coordinates, each sourced | 1686 plaque on Rua do Salvador | Hooks when passing by; "what is this?" |
| **City curiosity memory** | Context facts **without an address** — history, architecture, names **and living culture** — tagged by theme, neighbourhood and visual trigger, each with source, confidence and validity (perennial / seasonal / verify) | Why façades have tiles; the 1755 earthquake; Eixample's cut corners; "fer el vermut"; the caganer | General questions ("why are the buildings colourful?"), topics between points, links between stories |

- First cut: AI draft with sources + human review, 15–20 items per city (`memoria/bcn.md` reviewed, `memoria/lis.md` draft).
- Living culture ages: the curator uses a "verify" item only if its verification date is recent; seasonal items only in season.

### Token-saving principle

**Most of the conversation is decided before the walk.** Hooks, suggested questions and their answers are generated offline in batch, verified, and cached. On the street an LLM is called only for a free-form question or a photo, and then with a small context (the point card and retrieved curiosities, never the full conversation).

### Components

```
OFFLINE (per city = "city skill")
  Wikipedia ca/es/pt/en + OSM + Wikidata + heritage sites
        │
        ▼
  [Extractor]   → point cards + city curiosity memory (no coordinates, tagged)
  [Curator]     → "surprising × obvious" score, layer, priority
  [Writer]      → per point: 1-sentence hook + 1 question + 3 suggested questions with answers (per language)
  [Verifier]    → every generated sentence must be supported by a fact in the card; otherwise dropped
  [Vision-ref]  → reference photo per point (Wikimedia Commons)
        │
        ▼
  city pack: cards + memory + scripts + reference photos + local names

ON THE STREET
  GPS → trigger and queue (no LLM)
  Local curator → at most 1 hook every N minutes; between points, one curiosity (no LLM)
  TTS → speaks the pre-generated hook; shows 3 suggested questions (no LLM)
  Tap a suggestion → pre-generated answer, as audio (no LLM)
  Microphone (push to talk) → transcript
        │
        ▼
  [Router]        small model, ~300 tokens: "tell me more" | about this point |
                  general city question | "what is that?" | stop
     ├─ "tell me more"   → next pre-generated chunk (no LLM)
     ├─ about the point  → [Talker]: point card + 3-turn summary
     ├─ general city     → [Talker]: 3–5 curiosities retrieved from memory (tags/embeddings)
     │                     → nothing fits: general knowledge, FLAGGED as unverified
     ├─ photo            → [Vision]: photo + 10–20 candidates within 100 m → one of them or "none"
     └─ stop             → silence
  Visible waiting state while preparing ("thinking…")
  Answers always as short audio (2–3 sentences), labelled [verified: source] or [general]
  Session memory: what was heard and liked, not the transcript
```

**Why micro-agents:** each agent gets only what it needs (router never sees cards; talker never sees full history; vision never sees the conversation); different model sizes per task; **geo-restricted vision [Hypothesis]** turns "which building on Earth?" into "which of these 15?", cheaper and more accurate on neighbourhood façades.

### UI ideas adopted (Lore study, Bella Goldberg — interface reference only, no user research)

> Re-evaluated on 2026-12-01 in `docs/UX-REVIEW.md` §4: one spoken question instead of reading three buttons while walking; audible waiting state; pre-generated audio + Media Session as a cheap step toward "works with the app closed".

Missed stories kept ("passed at 13:45") · suggested questions · answers as audio in the same player · visible waiting state · works with the app closed via notification (needs native app) · permissions explained before the OS prompt, account last.

### Risks and cheapest test first

| Risk | Cheap measurement |
|---|---|
| People don't want to talk while walking | Wizard of Oz: half narration, half Balthazar as guide by phone |
| Being asked questions annoys | "Did you want to turn it off?"; share of ignored questions |
| General questions without verified answer | In Wizard of Oz, log each free question and whether the memory answered it |
| Voice latency | LLM prototype: target <2 s to start speaking **[Hypothesis]** |
| Speech recognition in iPhone browser | Test Web Speech recognition in Safari before choosing web vs native |
| Hallucination | Offline verifier; talker bound to cards and memory; [general] label otherwise |
| Cost per minute | Measure tokens per session; target most turns with no LLM |
| Exposed API key | Needs a minimal server/proxy; GitHub Pages alone is not enough |

### Build order (only if the test passes)

1. Curiosity memory + point cards for the test neighbourhoods (data and verification, no app).
2. Writer + verifier in batch; measure how much the verifier rejects.
3. Hybrid prototype: hooks, suggested questions, push-to-talk, router + talker.
4. Missed stories and geo-restricted vision.
5. Personas and achievements (backlog), last.
