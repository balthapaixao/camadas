---
name: memory-batch
description: Write one batch of the Camadas city memory (memoria/places/batches/<city>-NNN) — fetch its sources, write the English hooks, translate to pt and es, validate and open a PR. Use when a human assigns you a batch (e.g. "do bcn-004") or asks to extend the city memory in parallel with other tools.
---

# Write a city-memory batch

Many people and AI tools (Claude, Cursor, Codex, Copilot, Gemini) can work at the same time because **each batch is its own set of files**: nobody edits a shared file until the merge. A human assigns batches; take only the ones you were given.

The app only speaks text from the city memory (D25, D26). What you write here is exactly what people will hear, so the bar is: true, short, sourced, and in the person's language.

## 0. Before you start
- Run the session start (skill `session-start`). Work on a branch `<author>/memory-<batch>` (e.g. `partner/memory-bcn-004`).
- `python3 scripts/memory.py status` — check your batch exists and is `todo` or `sourced`.
- If `memoria/places/batches/` has no batches for the city yet: a human or one agent runs `python3 scripts/memory.py collect <city>` then `plan <city>` **once**, in its own PR, before anyone writes.

## 1. Sources (needs internet to *.wikipedia.org)
```
python3 scripts/memory.py sources <batch>
```
Writes `memoria/places/sources/<batch>.json`: the intro of every place in every language it exists in. **This file is the only material you may use.** Do not browse, do not use what you remember. If your environment cannot reach Wikipedia, stop and ask the human to run this one command; then continue.

## 2. Write (English first)
Create `memoria/places/batches/<batch>.hooks.json`:
```json
{"batch": "bcn-004", "pivot": "en", "written": "YYYY-MM-DD by <tool/model>", "reviewed": false, "places": {
  "Q123": {
    "title": {"en": "…", "pt": "…", "es": "…"},
    "en": {"hook": "1–2 sentences + one question that 'more' answers.", "more": "One short part that answers it."},
    "pt": {"hook": "…", "more": "…"},
    "es": {"hook": "…", "more": "…"},
    "sources": ["https://ca.wikipedia.org/wiki/…"],
    "confidence": "high | medium (why)",
    "care": "only for sensitive places: how to narrate",
    "validity": "only for living businesses or events: what to verify before use"
  },
  "Q456": {"skip": "thin source: one sentence, no fact worth telling"}
}}
```
Rules (skill `city-memory`, places memory):
- Read the intro in **every** language of the place; the richest is often the local one (Catalan in Barcelona, Portuguese in Lisbon).
- Write in **English** first. `hook` ≤ 200 characters, `more` ≤ 300. One concrete fact beats three vague ones. The question must be answered by `more`, never by something not in the sources.
- Only facts from the sources file. Numbers and dates exactly as written. Conflicts between languages: use the most specific, note it in `confidence`.
- Legends as legends ("tradition says", "as the story was told").
- Sensitive places (war, repression, executions, accidents): serious tone, **no question**, no political side, `care` filled.
- Shops, bars, events: `validity` filled; never claim "oldest" or "best" unless the source says so.
- `skip` with a reason when the source is too thin, it is not a place (an event, an institution's HQ, a whole district already covered), or the coordinates are wrong.
- No exclamation marks, no ALL CAPS, no brackets, no placeholders.

## 3. Translate last
From **your English text** (not from the source) to `pt` (Brazilian Portuguese, "você") and `es` (Spain Spanish, "tú"). Same facts, same question, natural in each language. Translate `title` too; keep proper names as locals write them.

## 4. Check
```
python3 scripts/memory.py check memoria/places/batches/<batch>.hooks.json
python3 scripts/handoff.py check
```
Read three hooks aloud in each language. Then checkpoint (skill `session-checkpoint`) and open a PR titled `memory: <batch>` whose description lists places written, places skipped and why.

## 5. Review (a different person or model)
A reviewer opens `sources/<batch>.json` next to `batches/<batch>.hooks.json` and, for every place, checks: each claim is in the sources; the question is answered by `more`; pt and es say the same as en; tone rules. Comments go on the PR. Only a human sets `"reviewed": true`.

## 6. Merge (one at a time, after PRs are merged)
```
python3 scripts/memory.py merge <city>
python3 scripts/sim_check.py
```
Folds every batch file into `memoria/places/<city>.hooks.json` and removes the merged batch files (the sources files stay as provenance). Do it on its own branch, never in parallel with another merge.
