---
name: camadas-ui
description: Design brief, tokens and walking-use checklist for any visual or interaction change to the Camadas app (index.html now, the hybrid guide later). Use together with frontend-design before changing layout, colours, type, copy or controls.
---

# Camadas UI

Read `docs/UX-REVIEW.md` first: it has the measured problems, the decisions and what is frozen. Then use the generic skill `frontend-design` for the plan → review → build → critique loop. This skill is the brief that loop needs.

## The brief (subject, audience, job)
- **Subject:** a city told in depth layers. 0 Icons, 1 Known, 2 City, 3 Neighbourhood. The layer is **ordinal** (how deep you go), not a category.
- **Audience:** a person **walking**, phone in one hand or in the pocket, earphones on, in Lisbon or Barcelona sun. Tourist or curious resident.
- **Primary job of the screen:** almost none. Audio is the product. The screen exists for three moments: start/stop, react to the story that just played (like, dislike, skip, more), and see where the stories are.

## Hard constraints
1. **Eyes on the street.** Every action needed while walking is reachable with the thumb without scrolling, at the bottom of the screen. Touch targets ≥ 44 × 44 px.
2. **Glance, don't read.** What is playing must be identifiable in under a second: title + layer. Long text is optional and scrolls inside its own box.
3. **Sunlight.** Text contrast ≥ 4.5:1 everywhere (≥ 7:1 for the playing title is the goal). Never put text on a layer colour without checking it (`onColor()` in `index.html` does this for the badge).
4. **The test is the priority.** During the field test (2026-12-05 → 2026-12-13) the UI is frozen; both cities must run the same version. Visual redesign happens after 2026-12-14.
5. **CSV contract** and `APP_VERSION` bump: follow the skill `prototype-change`.
6. **UI copy in Portuguese**, sentence case, active verbs, no apologies in errors. Same action keeps the same name everywhere ("Pular" → logged as `skip`).

## AI-default traits present in v2.x (do not add more; remove in the redesign)
- Warm off-white background with a high-contrast serif display (Fraunces) — trait 1 in `frontend-design`.
- ALL-CAPS tracked badge ("CAMADA 0 · ÍCONES").
- Meta strings joined with middle dots ("Wikipédia (pt) · 1.347 visitas em 30 dias · fonte").
- Four unrelated categorical colours for an ordinal scale.

## Proposed direction for the redesign (after the test — [Hypothesis], not decided)
- **One memorable element: the depth gauge.** Four stacked strata, filled down to the current layer, used in the player, on markers and as the layer filter ("até onde descer"). It replaces the caps badge and the four chips.
- **Palette (6 tokens):** Pedra `#E8ECEA` (background), Branco `#FFFFFF` (surface), Basalto `#1E2427` (ink, 15.7:1 on white), and a depth ramp from surface to deep: `#E3A13B` → `#C2603A` → `#86396B` → `#283A84`. The ramp is ordinal (light to dark = shallow to deep). Light shades need a dark outline on the map (L0 is 1.9:1 against map tiles).
- **Type:** one family, Atkinson Hyperlegible Next (Google Fonts, OFL; designed for legibility for low-vision readers), 400 and 700. Drop Fraunces + Inter.
- **Layout:** map full-bleed; one slim top bar (city, depth filter, menu); bottom player with three states:
  ```
  idle            playing                 expanded (tap title)
  ┌───────────┐   ┌──────────────────┐    ┌──────────────────┐
  │  [Começar]│   │ ▮▮▯▯ Do bairro    │    │ ▮▮▯▯ Do bairro    │
  └───────────┘   │ Rua do Salvador  │    │ Rua do Salvador  │
                  │ [Gostei][Não]    │    │ texto…  (scroll) │
                  │ [Pular][Conta +] │    │ fonte            │
                  └──────────────────┘    │ [Gostei][Não]... │
                                          └──────────────────┘
  ```
- Left-aligned text, no cards inside cards, no decorative motion; one motion only: the gauge filling when a new story starts.

## Checklist before opening a PR with UI changes
- [ ] Screenshot at 375 × 812 in light and dark, idle and playing with a long Wikipedia text: all action buttons visible without scrolling.
- [ ] Contrast checked for every text/background pair you touched (write the ratios in the checkpoint).
- [ ] Keyboard focus visible; `prefers-reduced-motion` respected.
- [ ] Copy reviewed: sentence case, active verbs, no "·" meta strings added.
- [ ] Both simulated routes run (skill `prototype-change`).
