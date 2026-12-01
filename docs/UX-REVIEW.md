# UX review — 2026-12-01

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
| `taste-skill` (`design-taste-frontend` 2.5.1, praça) | No | No licence file found (cannot redistribute in a public repo); 40 MB / 1,631 files; installs a Stop hook that runs `node gate.mjs` automatically (Node 22+, Chrome); aimed at company and landing sites. Balthazar can keep using it locally. |
| `webapp-testing` (praça, not in the request) | Not yet — **suggested** | Playwright; could automate the two simulated routes in `prototype-change`. Needs Balthazar's OK. |

## 6. Open questions
- Adopt `webapp-testing` to automate route checks? (balthazar)
- Is the redesign direction (depth gauge, ramp, one font) worth a 1-day mock after the test, or does the test outcome come first? Default: test outcome first.
