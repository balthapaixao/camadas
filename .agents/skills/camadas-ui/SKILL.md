---
name: camadas-ui
description: Design brief, tokens and walking-use checklist for any visual or interaction change to the Camadas app (index.html now, the hybrid guide later). Use together with frontend-design before changing layout, colours, type, copy or controls.
---

# Camadas UI

Read `docs/UX-REVIEW.md` first (measured problems, what v3 changed, open questions). Use the generic skill `frontend-design` for the plan → review → build → critique loop. This skill is the brief and the system that loop works inside. Copy and colour rules borrowed from Balthazar's local `taste-skill` are written out below; that skill is not in the repo (no licence file).

## The brief (subject, audience, job)
- **Subject:** a city told in depth layers. 0 Icons, 1 Known, 2 City, 3 Neighbourhood. The layer is **ordinal** (how deep you go), not a category.
- **Audience:** a person **walking**, phone in one hand or in the pocket, earphones on, in Lisbon or Barcelona sun.
- **Primary job of the screen:** almost none. Audio is the product. The screen serves start/stop, reacting to the story just heard (more, skip, like, dislike), and the map.

## Hard constraints
1. **Eyes on the street.** Every action needed while walking is reachable by thumb without scrolling, at the bottom. Touch targets ≥ 44 px.
2. **Short turns.** A story starts with a hook (2 sentences, ≤ 260 characters); "Conta mais" adds one short part (≤ 320, ending on a full sentence when possible) per tap. Never read a whole article unasked.
3. **Glance, don't read.** Gauge + layer name + title identify the story in under a second. Long text scrolls inside its own box.
4. **Sunlight.** Text contrast ≥ 4.5:1. Text on a pastel layer colour is always ink `#1f2b2a`.
5. **CSV contract** and `APP_VERSION` bump: skill `prototype-change`. Run `python3 scripts/sim_check.py` before a PR.
6. **UI copy in Portuguese, English and Spanish** (`I18N`). Portuguese is the reference; the other two say the same thing in their own idiom.

## The system (v3, implemented)
- **Idea:** the four layers are strata from sun to water. Pastel strata carry the identity; a grey map keeps quiet under them; ink carries the actions.
- **Layer ramp (pastel, ordinal):** sol `#f5d77e` → damasco `#f5b994` → sálvia `#a8d5b5` → água `#9cc3e4`. Same in light and dark. Markers: pastel fill, ink stroke; heard = faded.
- **Neutrals:** light `--bg #eef3f1`, `--surface #ffffff`, `--fg #1f2b2a`, `--muted #566461`, `--line #d3ddd9`. Dark `#172120 / #1f2a29 / #e6eeeb / #9db0ab / #2f3d3b`.
- **Actions:** `button.act` = ink fill (inverts in dark). "Conta mais" takes the current layer's pastel. Everything else: outline buttons.
- **Map:** tiles in greyscale (`.leaflet-tile-pane` filter; inverted in dark).
- **Type:** one family, Atkinson Hyperlegible Next 400/700 (Google Fonts, OFL), body 16 px, title 21 px. No serif display.
- **Top bar (v3.2):** city picker (flexible width), language picker PT · EN · ES (68 px), settings as a gear icon (44 px). The app name is visually hidden (kept for screen readers) so the pickers fit at 375 px.
- **Language:** one choice drives screen text, voice and Wikipedia. All UI strings live in `I18N` in `index.html`; never hard-code a visible string, add it to all three languages. `sim_check.py` fails if Portuguese words remain on the EN or ES screen.
- **Layer control:** four buttons under the top bar ("Ícones", "Conhecidos", "Cidade", "Bairro" + count). Each switches on and off by itself (v3.8, D31: people wanted layer 2 or 3 alone); the last one on stays on. Logged as one `layer_toggle` per tap.
- **Player:** gauge (4 bars filled down to the layer) + "Do bairro, a 20 m" + title + text + source line + 2 × 2 actions: Conta mais | Pular / Gostei | Não curti.
- **Motion:** only the gauge fill (0.4 s). `prefers-reduced-motion` turns it off.

## Copy rules (frontend-design + taste-skill)
- Sentence case. **No ALL CAPS, no exclamation marks, no middle-dot meta strings** ("A · B · C"): write a sentence ("Wikipédia em português, 1.347 visitas no mês.").
- Buttons are a verb (+ object): "Começar passeio", "Conta mais", "Ouvir agora", "Salvar ajustes", "Baixar CSV".
- Status lines: one short sentence, what is happening or what to do ("Simulação. Toque no mapa para andar."). Errors say what to do, never apologise.
- Same action, same name everywhere. Facts instead of adjectives.
- **No violet or lavender** anywhere in the palette (taste-skill rule; also keeps the strata reading as sun → water).

## Checklist before a PR with UI changes
- [ ] `python3 scripts/sim_check.py --shots shots` passes (both routes, light and dark: buttons in view and ≥ 44 px, CSV header, no silent cut-offs). Look at the screenshots.
- [ ] Real device or browser at 375 × 812 with live Wikipedia (branch preview: `https://raw.githack.com/balthapaixao/camadas/<commit>/index.html`).
- [ ] Contrast checked for every text/background pair you touched.
- [ ] Copy reviewed against the rules above; optional: taste-skill's `copy-lint.mjs` on `index.html` (it is English-centred; read its output with that in mind).
