---
name: prototype-change
description: Rules and verification steps for changing the Camadas field prototype index.html (map, layers, narration, data fetching, event log). Use before editing index.html or anything it loads (osm/*.json).
---

# Changing the prototype (`index.html`)

## Constraints
- Single HTML file, no build step, no framework, no server, **no API keys**. External libs only from a CDN already used (Leaflet on cdnjs).
- **CSV contract** (`docs/EVENT-LOG.md`): never reorder/rename/remove v1 base columns (`t, tester, mode, lang, type, key, title, layer, src, views, lat, lon`); add fields only by appending keys in `logEvent()`; document new event types in `docs/EVENT-LOG.md` in the same PR.
- Bump `APP_VERSION` whenever behaviour changes.
- During the field test (2026-12-05 → 2026-12-13) the deployed version is **frozen** per city (git tags `teste-bcn`, `teste-lis`). Only bug fixes, agreed with Balthazar.
- UI text stays in Portuguese.

## Verify before opening a PR
0. Run `python3 scripts/sim_check.py --shots shots` (Playwright, skill `webapp-testing`; Wikipedia mocked, add `--live` for the real API, `--leaflet DIR` if the CDN is blocked). It covers steps 3–4 below in light and dark; still look at the screenshots and do step 2 on a real phone for GPS and voice.
1. Syntax: extract the `<script>` block and run `node --check` on it (or open the browser console and look for errors).
2. Serve over HTTPS or localhost (`python3 -m http.server` works for simulation; GPS needs HTTPS → test on GitHub Pages after merge, or a preview host).
3. Simulation **Lisboa** and **Barcelona**: choose the city, press Start, let the route run. Check in the console or the Registro dialog:
   - `fetch` events for `wiki` and `osm` with no `fetch_err` (inside the test areas `osm` should be `fetch_via=cache`);
   - every `narrated` has a matching `finished` or `skip` (no silent cut-offs; see D7);
   - layer counts look plausible (anchors in `docs/field-test-plan.pt.md` §3).
   Tip: to avoid sound, temporarily override `speak=(t,cb)=>setTimeout(()=>cb&&cb(true),1500)` in the console.
4. Export CSV and confirm the header still starts with the v1 columns in order. `python3 scripts/handoff.py check` also verifies the `logEvent()` key order.
5. Record what you verified under "How to verify" in your checkpoint.
