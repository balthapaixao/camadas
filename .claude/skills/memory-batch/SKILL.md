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
    "style": 2,
    "en": {"hook": "1–2 spoken sentences, no closing question.", "more": "One short part that carries on the same conversation."},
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
- Write in **English** first. `hook` ≤ 200 characters, `more` ≤ 300. One concrete fact beats three vague ones.
- **Style (D33, Balthazar 2026-12-02): talk, do not quiz.** Write as a friend who lives here, walking beside the listener: flowing spoken sentences, one surprising fact told well. **No closing question**: the listener asks (they tap "Conta mais", later they talk to the guide). A question inside the text only when a person would really say it, rarely. The hook may end on an open thread (a statement, not a question) that `more` picks up; `more` continues the same conversation and never repeats the hook. Plain words: explain or drop jargon (modernisme, noucentisme, nave, eclectic, polychrome, ashlar…). Write for the ear: no parentheses, lists, semicolons or abbreviations; years as people say them; few names and numbers per sentence. The app says the title first, so do not open the hook with it.
- Only facts from the sources file. Numbers and dates exactly as written. Conflicts between languages: use the most specific, note it in `confidence`.
- Legends as legends ("tradition says", "as the story was told").
- Sensitive places (war, repression, executions, accidents): serious tone, no political side, `care` filled.
- Shops, bars, events: `validity` filled; never claim "oldest" or "best" unless the source says so.
- `skip` with a reason when the source is too thin, it is not a place (an event, an institution's HQ, a whole district already covered), or the coordinates are wrong.
- No exclamation marks, no ALL CAPS, no brackets, no placeholders.
- **Address (D37, Balthazar 2026-12-06):** when the sources give the street and number, open the hook with it as a short spoken tag (`Carrer de l'Hospital, number 97.` / `número 97.`; a corner: `Corner of X and Y.`) and store it in `"address"`. Most useful for places that are gone or hard to spot, so the listener knows where to look. Use the street names as locals write them; never invent a number.

## 3. Translate last
From **your English text** (not from the source) to `pt` (Brazilian Portuguese, "você") and `es` (Spain Spanish, "tú"). Same facts, natural in each language, spoken rhythm (not word for word). Translate `title` too; keep proper names as locals write them.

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

## Rewrite batches (`<city>-rNNN`, backlog 16, D33)
The first texts were written as quizzes (1,245 of 1,306 hooks ended with a question). Rewrite batches put the existing places into the conversational style above.
- A human or one agent plans them once: `python3 scripts/memory.py rewrite-plan <city> --size 16` (nearest to the city's walk first; add `--max N` for a few at a time). To plan only the places along the participant-session route: `--along route --within 60` (D34; used for `bcn-r010`…`r015`). `merge` deletes merged batch files, so after a merge pass `--start <next free number>` (check `git log`) or numbering restarts at r001. Each `batches/<city>-rNNN.todo.json` carries the current entry (`current`) and the `sources_file` it was written from (missing for a few early Lisbon/Barcelona places: then use only the facts already in `current`).
- Write `batches/<city>-rNNN.hooks.json` in the same format as a new batch, **full entries** with `"style": 2`. Keep `title`, `sources`, `confidence`, `care`, `validity` unless a source shows they are wrong. **No new facts** beyond `current` and its sources file; you may drop weak or hard-to-say ones. A place that turns out too thin can become `skip` with a reason.
- English first, then pt and es from your English. `memory.py check` fails a style-2 hook that ends with "?".
- `memory.py merge <city>` replaces the existing entries with the rewritten ones. Then run `python3 scripts/tts.py <city>` (on the Mac, D32): only changed texts are made again.

