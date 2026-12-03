# UX review — 2026-12-01

> Sections 1–6: review of v2.1 and the v2.2 fixes. Section 7: the v3 redesign done the same night, after Balthazar asked to stop waiting for the test ("desconsidere os prazos").

Review of the field prototype (`index.html` v2.1) and of the UX decisions for the proposed hybrid guide (`docs/ARCHITECTURE.md` Part 2), using the skill `frontend-design` and the Camadas brief in the skill `camadas-ui`. Tags: **[Measured]** observed here · **[Fact]** external with source · **[Hypothesis]** to validate.

## 1. Method
- Live app on GitHub Pages, built-in browser emulating a 375 × 812 phone (dark scheme), Lisbon simulated route, first story (Praça do Comércio, Wikipedia pt).
- Element positions read from the DOM; contrast ratios computed with the WCAG relative-luminance formula.
- Judged against the brief: a person walking, one hand, sun, earphones; audio is the product, the screen serves start/stop, reacting to a story, and the map.

## 2. Findings on the prototype

| # | Finding | Evidence | Impact |
|---|---|---|---|
| F1 | **Feedback buttons were below the fold while a long story plays.** "Gostei / Não curti / Pular" started at y = 885 px and "Quero mais deste" at 931 px in an 812 px viewport; the sheet scrolled as a whole. | [Measured] v2.1 | Participants must scroll to react. [Hypothesis] long texts come mostly from well-known (shallow-layer) articles, while neighbourhood items — OSM plaques especially — are short. If so, reactions would be **under-counted more on shallow layers**: a bias in the exact comparison the test is about (hypothesis 3, do people want to go deeper). |
| F2 | Touch targets 38 px high. | [Measured] | Below the 44 px floor for one-handed use while walking. |
| F3 | Layer badge text fails contrast: white on layer 1 `#c98a1b` = 2.94:1 (light); in dark mode all four layer colours give 2.0–3.1:1 with white. | [Measured] | 11 px caps text unreadable in sun. |
| F4 | Header takes 172 px (21 % of the screen): title, city, four layer chips, two buttons, wrapping onto three lines. While a story plays the map shrinks to 274 px. | [Measured] | The chips and "Registro" are researcher controls, not walker controls. Acceptable for the test; wrong for the product. |
| F5 | Visual language uses several AI-default traits listed in `frontend-design`: warm off-white + Fraunces serif display, ALL-CAPS tracked badge, middle-dot meta strings, four unrelated colours for an ordinal scale. | Review | Reads as generic, and the colours hide the one idea the product has: depth. |
| F6 | Four explicit reaction buttons per story. | Review | High effort while walking. Implicit signals already logged (`finished`, `skip`, `deeper`) are probably more reliable than taps. [Hypothesis] |

## 3. Changes made now (v2.2, before the freeze)
Only what protects the field-test measurement or is an accessibility bug. No visual redesign: both cities must run the same version and the freeze starts 2026-12-05.

- **F1:** the sheet no longer scrolls as a whole; only the story text scrolls inside its own box, and the four buttons sit in a 2 × 2 grid always visible. [Measured] after the change (same story, same viewport): buttons at y = 706–802 px, all inside 812 px; text box 123 px with internal scroll.
- **F2:** buttons in the bottom sheet are 44 px high.
- **F3:** the badge picks dark or white text, whichever contrasts more (`onColor()`).
- Text box scrolls back to the top when a new story starts.
- `APP_VERSION` → `v2.2-2026-12-01`. CSV columns, event types and labels unchanged.

## 4. Decisions on the product UX (re-evaluated)

| Decision (source) | Verdict | Why |
|---|---|---|
| Hybrid: guide asks, explains on request (D13) | **Keep** | Still the differentiator; the field test measures it (Wizard of Oz). |
| Three suggested questions on screen after each hook (Lore, D13) | **Change** | Reading three buttons while walking breaks "eyes on the street". Proposal: the guide ends with **one** spoken question; the three suggestions are on screen for whoever looks; the primary answer channel is push-to-talk. [Hypothesis] — check in the Wizard-of-Oz sessions how often people look at the phone. |
| Answers as audio in the same player (Lore) | **Keep** | |
| Visible waiting state (Lore) | **Keep**, but also audible (short earcon) | The person is not looking. [Hypothesis] |
| Missed stories list "passed at 13:45" (Lore) | **Keep, promote** | Solves "I was crossing the street"; cheap. |
| Works with app closed (Lore; native) | **Keep as goal**; new cheap step | Pre-generated audio files (already planned to save tokens) played through an `<audio>` element can use the Media Session API (lock-screen and earphone play/pause/next). Web Speech has no such controls. [Hypothesis] — verify on iOS Safari and Android Chrome before choosing web vs native; GPS in background still needs native. |
| Four layer chips in the header (prototype) | **Change after test** | Becomes one depth control "até onde descer" in the player/menu (see the depth gauge in `camadas-ui`). |
| "Registro" visible to participants (prototype) | **Keep for the test**, move into Ajustes after | Balthazar exports the CSV from it during sessions. |
| Four reaction buttons (prototype) | **Keep for the test**; after: "Pular" and "Conta mais" primary, like/dislike secondary | F6. Decide with test data: compare tap rate vs `finished`/`skip`. |
| Visual identity (prototype) | **Redesign after 2026-12-14** | Proposed direction in `camadas-ui`: depth gauge as the one memorable element, ordinal colour ramp, Atkinson Hyperlegible Next. [Fact] it is a free font on Google Fonts released in 2025 by the Braille Institute for low-vision legibility (https://lbbonline.com/news/applied-design-launches-atkinson-hyperlegible-next-typeface). |

## 5. Design skills added to the repo

| Skill | In repo? | Why |
|---|---|---|
| `frontend-design` (Anthropic, Apache 2.0) | **Yes**, `.agents/skills/frontend-design/` with its `LICENSE.txt`, unchanged | Generic process: plan tokens, review against the brief, build, critique; list of AI-default traits. Vendored so the partner's tools (Cursor, Codex, Copilot, Gemini) see it too. The copy in Balthazar's `praca-skills` is byte-identical. |
| `camadas-ui` (new) | **Yes** | The Camadas brief, constraints, tokens, checklist. |
| `theme-factory` | No | Ten preset themes for slides/docs/artifacts; not app tokens. |
| `brand-guidelines` | No | It is Anthropic's own brand. |
| `canvas-design` | No | Static posters/art (5.4 MB with fonts). Could help a recruitment flyer for the test; use it from Claude when needed. |
| `algorithmic-art`, `paint`, `slack-gif-creator` | No | Not about the app UI. |
| `web-artifacts-builder` | No | React + build pipeline; conflicts with "single file, no build step". |
| `taste-skill` (`design-taste-frontend` 2.5.1, praça) | No, **used from Balthazar's machine** in v3 | No licence file found (cannot redistribute in a public repo); 40 MB / 1,631 files; installs a Stop hook that runs `node gate.mjs`. Its rules that fit an app (copy, no violet/lavender, 44 px, contrast) are written into `camadas-ui`; its `copy-lint.mjs` was run on v3. |
| `webapp-testing` (praça, Apache 2.0) | **Yes** (v3, approved by Balthazar) | Drives `scripts/sim_check.py`, which automates the two simulated routes. |

## 6. Open questions (v2.2) — answered
- `webapp-testing`: adopted.
- Redesign before or after the test: before (Balthazar, 2026-12-01). See section 7.

## 7. v3 redesign (2026-12-01, night)

Asked by Balthazar: use taste-skill, pastel tones, redesign now, shorter texts for more interactivity.

### Plan (frontend-design plan pass)
- **Idea:** the layers are strata from sun to water. That one idea carries the look; everything else stays quiet.
- **Colour:** pastel ordinal ramp sol `#f5d77e`, damasco `#f5b994`, sálvia `#a8d5b5`, água `#9cc3e4`; neutrals mist `#eef3f1`, white, ink `#1f2b2a`. No violet or lavender (taste-skill rule). Ink is the only strong colour, kept for the main action.
- **Type:** Atkinson Hyperlegible Next only (outdoor legibility; replaces Fraunces + Inter).
- **Layout:** slim top bar (name, city, Ajustes) + depth control; grey map; player with gauge, title, short text, source sentence, 2 × 2 actions.
- **Review against the brief:** the first pass kept white text on pastel for the main button; changed to ink text (contrast). "Registro" left the top bar (researcher control) for Ajustes. The four on/off chips became a depth control, because the product question is how deep people go, not which layer they toggle.

### Shorter texts, more turns
- v2.2 read up to 4 Wikipedia sentences per story. [Measured] The Praça do Comércio text needed 261 px of height in a 123 px text box on a 375 × 812 screen, about twice what fits.
- v3: **hook** = 2 sentences, at most 260 characters. Wikipedia openings are often one long definition (Praça do Comércio: 300+ characters in sentence 1), so a long first sentence is cut at its last comma and closed with a full stop.
- **"Conta mais"** (was "Quero mais deste") plays the **next part** only, at most 320 characters, finishing the sentence when it ends within 1.5×. One tap, one short turn; the person decides how deep to go. [Measured] Barcelona, Línea 6: hook 257 characters, parts 309 and 316.
- The first wiki story of a session ends with "Quer mais? Toque em Conta mais." (logged as `cue=1`) to teach the gesture once.
- Copy across the UI shortened: status lines are one short sentence; meta strings with "·" became sentences; buttons are verbs.

### Measured after the change
- `scripts/sim_check.py` (Playwright, mocked Wikipedia): Lisbon and Barcelona, light and dark: every button inside 375 × 812 and ≥ 44 px; CSV v1 header intact; every `narrated`/`deeper` ends in `finished` or `skip`; OSM from cache; no console errors.
- Real browser (branch preview, live Wikipedia, 375 × 812): font loads; OSM cache 321 ms; Wikipedia 2.1 s; first story Praça do Comércio hook 151 characters + cue; "Conta mais" logs `deeper` with `part`.
- taste-skill `copy-lint.mjs`: 0 FAIL, 0 WARN (it is English-centred; it still catches caps, exclamation marks and residue).

### Known limits
- Hooks are still the first sentences of Wikipedia, which are definitions, not hooks. Real hooks need the offline Writer + Verifier (`docs/ARCHITECTURE.md`, build order 2).
- Metro lines still pass the non-place filter in Barcelona ("Línea 6"); see D4.
- v3 numbers are not comparable with v2 CSVs (`docs/EVENT-LOG.md`, Comparing versions).

## 8. Language picker (v3.2, same night)

- Balthazar asked for a choice between Portuguese, English and Spanish, for everything at once (screen, voice, Wikipedia), and to drop Catalan.
- Top bar: city | PT · EN · ES | gear. [Measured] With the picker added, "Simulate Barcelona" was cut to "Simula" at 375 px; settings became a 44 px gear icon and the visible app name was hidden (screen readers keep it).
- [Measured] Branch preview, live Wikipedia: EN in Barcelona and ES in Lisbon play articles in that language; `<html lang>` follows.
- [Measured] Lisbon in Spanish: 0 icons, 1 known, 12 city, 47 neighbourhood. The thresholds are per language, calibrated on each language's own city (es on Barcelona). A foreign-language Wikipedia has fewer views for the same place, so everything sinks one or two layers. Open question in STATUS: thresholds per city and language.
- Catalan removed (D23). [Measured] earlier (README): along the Barcelona route, Catalan Wikipedia had 555 distinct geotagged articles, Spanish 329, Portuguese 19.

## 9. Pilot walk (2026-12-02) — depth control reverted

- The v3 depth control ("até onde descer", D21) answered a research question, not the walker's: Balthazar wanted to hear only layer 2 or only layer 3 and could not. v3.8 returns to four independent buttons (D31); the last one on cannot be switched off, so the walk never goes silent without explanation.
- Open: whether people need a one-tap "só esta camada" (long press). Not built; watch the `layer_toggle` sequences in the field test.

## 10. UX study (2026-12-03)

References, measured findings and ten proposals (pacing, dwell, welcome screen, walk summary, layer earcons, lock screen, player, map, "O que é isso à frente?", native shell): `docs/UX-STUDY-2026-12.md`, sketches in `docs/ux/`. Backlog 18–25.
