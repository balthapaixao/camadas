---
name: city-memory
description: Format, sourcing and review rules for the Camadas city curiosity memory files (memoria/bcn.md, memoria/lis.md, new cities). Use when adding, editing, translating or verifying curiosity items, or when drafting a memory for a new city.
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
