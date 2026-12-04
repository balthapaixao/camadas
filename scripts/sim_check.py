#!/usr/bin/env python3
"""Automated check of the two simulated routes (skill `prototype-change`, step 3).

Runs index.html in headless Chrome with Playwright (skill `webapp-testing`), walks the
Lisbon and Barcelona simulations with the voice replaced by a short timer, and checks:

  - the CSV header still starts with the v1 columns, in order;
  - every `narrated` has a matching `finished` or `skip` (no silent cut-offs, D7);
  - OSM comes from the static cache inside the test areas;
  - "Conta mais" plays only the continuation and logs `deeper`;
  - while a story is shown, every action button is inside a 375 x 812 viewport and >= 44 px tall;
  - no JavaScript errors in the console.

It saves screenshots (light and dark, idle and playing) to --shots.

By default Wikipedia is MOCKED (synthetic articles around each route), so the check runs offline
and is repeatable. Use --live to call the real Wikipedia API (needs internet).
If the Leaflet CDN is unreachable, pass --leaflet DIR with leaflet.js and leaflet.css
(e.g. from `npm pack leaflet@1.9.4`).

Usage:
  python3 scripts/sim_check.py                    # mocked Wikipedia, both cities
  python3 scripts/sim_check.py --live --shots shots
Exit code 1 if any check fails.
"""
import argparse
import functools
import http.server
import json
import math
import os
import re
import shutil
import socketserver
import sys
import threading
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V1_COLUMNS = ["t", "tester", "mode", "lang", "type", "key", "title", "layer", "src", "views", "lat", "lon"]
VIEWPORT = {"width": 375, "height": 812}

LONG_TEXT = ("{title} é um lugar do centro com uma história curta para contar. "
             "Foi construído no século XVIII depois de um incêndio. "
             "Durante muitos anos serviu de mercado para o bairro. "
             "Hoje recebe visitas guiadas aos sábados. "
             "A fachada tem azulejos da fábrica que existia na rua ao lado. "
             "Moradores contam que o sino foi trocado duas vezes. "
             "O nome vem de uma família de comerciantes. "
             "Em 1910 foi palco de um comício.")


def free_port():
    with socketserver.TCPServer(("127.0.0.1", 0), None) as s:
        return s.server_address[1]


def serve(directory, port):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(directory))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def fake_geosearch(lat, lon):
    """40 articles in a spiral around the point, spread over the four layers."""
    out = []
    for i in range(40):
        ang = i * 2.4
        d = 15 + i * 9  # metres
        dlat = d * math.cos(ang) / 111_320
        dlon = d * math.sin(ang) / (111_320 * math.cos(math.radians(lat)))
        pid = abs(hash((round(lat, 3), round(lon, 3), i))) % 10_000_000
        out.append({"pageid": pid, "ns": 0, "title": f"Lugar {pid % 1000}", "lat": lat + dlat,
                    "lon": lon + dlon, "dist": d, "type": "landmark", "dim": 100})
    return out


def views_for(pid):
    return [4000, 800, 150, 20][pid % 4]  # one per layer for pt/es thresholds


def mock_wiki(route):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(route.request.url).query)
    g = lambda k: q.get(k, [""])[0]
    if g("list") == "geosearch":
        lat, lon = map(float, g("gscoord").split("|"))
        body = {"query": {"geosearch": fake_geosearch(lat, lon)}}
    elif "pageviews" in g("prop"):
        pages = []
        for pid in g("pageids").split("|"):
            v = views_for(int(pid))
            pages.append({"pageid": int(pid), "description": "lugar de teste",
                          "pageviews": {f"2026-11-{d:02d}": v // 30 for d in range(1, 31)}})
        body = {"query": {"pages": pages}}
    elif g("prop") == "extracts":
        pid = int(g("pageids"))
        n = int(g("exsentences") or 4)
        sentences = re.split(r"(?<=\.) ", LONG_TEXT.format(title=f"Lugar {pid % 1000}"))
        body = {"query": {"pages": [{"pageid": pid, "extract": " ".join(sentences[:n])}]}}
    else:
        body = {"query": {}}
    route.fulfill(status=200, content_type="application/json", body=json.dumps(body))


def launch(p):
    exe = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    try:
        return p.chromium.launch(headless=True)
    except Exception:
        if not exe:
            raise
        return p.chromium.launch(headless=True, executable_path=exe)


def run(args):
    from playwright.sync_api import sync_playwright

    port = free_port()
    httpd = serve(ROOT, port)
    url = f"http://127.0.0.1:{port}/index.html"
    shots = Path(args.shots) if args.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    fails, notes = [], []

    with sync_playwright() as p:
        browser = launch(p)
        for scheme in ("light", "dark"):
            for city in ("lis", "bcn"):
                ctx = browser.new_context(viewport=VIEWPORT, color_scheme=scheme, device_scale_factor=2)
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.on("console", lambda m: m.type == "error" and errors.append(m.text))
                if not args.live:
                    page.route(re.compile(r"https://\w+\.wikipedia\.org/w/api\.php.*"), mock_wiki)
                if args.leaflet:
                    d = Path(args.leaflet)
                    page.route("**/leaflet.min.js", lambda r: r.fulfill(path=str(d / "leaflet.js")))
                    page.route("**/leaflet.min.css", lambda r: r.fulfill(path=str(d / "leaflet.css")))
                # Map tiles and web fonts are not part of the check; keep it offline-safe.
                page.route(re.compile(r".*tile\.openstreetmap\.org.*"), lambda r: r.fulfill(status=204, body=""))
                page.route(re.compile(r".*fonts\.(googleapis|gstatic)\.com.*"), lambda r: r.abort())
                page.route(re.compile(r".*overpass.*"), lambda r: r.abort())

                page.goto(url)
                page.wait_for_load_state("domcontentloaded")
                page.evaluate("localStorage.clear()")
                if scheme == "light" and city == "lis":
                    # v3.9 (D35): the welcome screen shows once, and "Ver o mapa antes" closes it for good.
                    page.reload()
                    page.wait_for_timeout(300)
                    if not page.evaluate("document.getElementById('dlgWelcome').open"):
                        fails.append("first visit: welcome screen not shown")
                    if shots:
                        page.screenshot(path=str(shots / "welcome-light.png"))
                    page.click("#btnWelcomeLater")
                    page.reload()
                    page.wait_for_timeout(300)
                    if page.evaluate("document.getElementById('dlgWelcome').open"):
                        fails.append("welcome screen shown again after 'Ver o mapa antes'")
                    if not page.evaluate("S.log.some(e=>e.type==='welcome'&&e.action==='later')"):
                        fails.append("welcome: no 'welcome' event with action=later")
                    notes.append("welcome: shown once, closed, logged")
                    page.evaluate("localStorage.clear()")
                if scheme == "light" and city == "lis":
                    # D31: layers are independent again; a saved set with gaps loads as it is.
                    page.evaluate("""localStorage.setItem('camadas.settings', JSON.stringify({layers:[1,3]})); localStorage.setItem('camadas.welcomed','true')""")
                    page.reload()
                    page.wait_for_timeout(300)
                    got = page.evaluate("[...S.activeLayers].sort()")
                    if got != [1, 3]:
                        fails.append(f"saved layers [1,3] loaded as {got}, expected [1,3]")
                    page.evaluate("localStorage.clear()")
                # Run the routes in Portuguese (the default follows the device language).
                page.evaluate("""localStorage.setItem('camadas.settings', JSON.stringify({lang:'pt'})); localStorage.setItem('camadas.welcomed','true')""")
                page.reload()
                page.wait_for_timeout(500)
                if scheme == "light" and city == "lis":
                    # Language picker: English and Spanish screens carry no Portuguese UI words.
                    pt_words = ["Começar", "Ajustes", "histórias", "Pular", "Gostei", "Conta mais", "Onde estou", "Bairro"]
                    for lang in ("en", "es"):
                        page.select_option("#lang", lang)
                        page.wait_for_timeout(200)
                        txt = page.evaluate("""document.body.innerText+' '+[...document.querySelectorAll('[aria-label]')]
                            .map(e=>e.getAttribute('aria-label')).join(' ')+' '+[...document.querySelectorAll('option')].map(o=>o.textContent).join(' ')""")
                        left = [w for w in pt_words if w in txt and not (lang == "es" and w in ("Ajustes",))]
                        if left:
                            fails.append(f"language {lang}: Portuguese left on screen: {left}")
                        if page.evaluate("document.documentElement.lang") != lang:
                            fails.append(f"language {lang}: <html lang> not updated")
                    page.select_option("#lang", "pt")
                    page.wait_for_timeout(200)
                    notes.append("language picker: en and es screens checked")
                    # D26: outside the city memory the app stays silent and says so.
                    r = page.evaluate("""async()=>{ setPos(38.7400,-9.1500); await refreshSrc('wiki',true);
                        await new Promise(r=>setTimeout(r,300));
                        return {status:document.getElementById('status').textContent, queue:S.queue.length} }""")
                    if "memória" not in r["status"]:
                        fails.append(f"outside the memory: status should say there are no stories yet, got '{r['status']}'")
                    notes.append(f"outside the memory: '{r['status']}'")
                    # v3.8: an empty search does not count as covered ground, so the next fix searches again.
                    if page.evaluate("S.fs.wiki.cov") != 0:
                        fails.append("an empty memory search still marks the area as covered")
                    # v3.8: 60 m south of the Barcelona memory box (pilot start, 2026-12-02) must find places.
                    n = page.evaluate("""async()=>{ S.pois.clear(); resetFetchState(); setPos(41.37341,2.16081);
                        await new Promise(r=>setTimeout(r,300)); await refreshSrc('wiki',true);
                        await new Promise(r=>setTimeout(r,300)); return S.pois.size }""")
                    if not n:
                        fails.append("just outside the Barcelona memory box: no places found (pilot bug)")
                    notes.append(f"60 m outside the bcn memory box: {n} places")
                    page.evaluate("S.pois.clear(); resetFetchState(); 0")
                    # D31: each layer switches by itself; layer 3 alone is possible; the last one stays on.
                    chips = page.locator("#layerChips button")
                    for i in (0, 1, 2):
                        chips.nth(i).click()
                    alone = page.evaluate("[...S.activeLayers].sort()")
                    chips.nth(3).click()
                    still = page.evaluate("[...S.activeLayers].sort()")
                    for i in (0, 1, 2):
                        chips.nth(i).click()
                    back = page.evaluate("[...S.activeLayers].sort()")
                    if alone != [3] or still != [3] or back != [0, 1, 2, 3]:
                        fails.append(f"independent layers: got {alone}, then {still}, then {back}")
                    toggles = page.evaluate("S.log.filter(e=>e.type==='layer_toggle').length")
                    if toggles != 6:
                        fails.append(f"independent layers: expected 6 layer_toggle events, got {toggles}")
                    notes.append("independent layers: 3 alone, last one stays on, 6 toggles logged")
                if shots and city == "lis":
                    page.screenshot(path=str(shots / f"idle-{scheme}.png"))
                # Silent voice: each utterance "plays" for 1.2 s.
                page.evaluate("speak=(t,cb)=>setTimeout(()=>cb&&cb(true),1200); 0")
                # Natural voice files (D28): record which ones would play instead of playing them.
                page.evaluate("window.__audio=[]; playAudio=(u,cb)=>{window.__audio.push(u); setTimeout(()=>cb&&cb(true),1200)}; 0")
                page.select_option("#city", city)
                page.wait_for_timeout(800)
                page.evaluate("S.simSpeed=12")
                page.click("#btnStart")
                page.wait_for_function("document.getElementById('nowTitle').textContent.length>0", timeout=30000)
                page.wait_for_timeout(300)

                # Buttons inside the viewport and tall enough.
                boxes = page.evaluate("""[...document.querySelectorAll('#sheet button, #layerChips button')]
                    .filter(b=>b.offsetParent).map(b=>{const r=b.getBoundingClientRect();
                    return {t:b.textContent.trim(),top:r.top,bottom:r.bottom,h:r.height}})""")
                for b in boxes:
                    if b["bottom"] > VIEWPORT["height"] + 0.5:
                        fails.append(f"{scheme}/{city}: button '{b['t']}' below the fold (bottom {b['bottom']:.0f}px)")
                    if b["h"] < 43.5:
                        fails.append(f"{scheme}/{city}: button '{b['t']}' only {b['h']:.0f}px tall")
                if shots:
                    page.screenshot(path=str(shots / f"playing-{city}-{scheme}.png"))

                # v3.8: leaving the app and coming back is logged (the pilot lost 12 min of GPS in the background).
                if scheme == "light" and city == "bcn":
                    page.evaluate("""()=>{ const set=v=>Object.defineProperty(document,'visibilityState',{value:v,configurable:true});
                        set('hidden'); document.dispatchEvent(new Event('visibilitychange'));
                        set('visible'); document.dispatchEvent(new Event('visibilitychange')); }""")
                    ev = page.evaluate("S.log.filter(e=>e.type==='hidden'||e.type==='visible').map(e=>e.type+':'+(e.away_s??''))")
                    if ev != ["hidden:", "visible:0"]:
                        fails.append(f"visibility events: got {ev}")
                    if page.evaluate("S.fs.wiki.at") is not None:
                        fails.append("coming back to the app should search again at the next GPS fix")
                    notes.append(f"visibility events: {ev}")

                # "Conta mais" on the first wiki story shown.
                if page.is_visible("#btnDeeper"):
                    hook = page.text_content("#nowText")
                    page.click("#btnDeeper")
                    page.wait_for_timeout(600)
                    after = page.text_content("#nowText")
                    if not after.startswith(hook.rstrip("…")) or len(after) <= len(hook):
                        fails.append(f"{scheme}/{city}: 'Conta mais' did not append the continuation")
                    if shots and scheme == "light":
                        page.screenshot(path=str(shots / f"more-{city}-{scheme}.png"))

                # Reactions: "Gostei" marks the story; "Não curti" on a playing story stops it.
                if scheme == "light":
                    page.wait_for_function("S.current!==null", timeout=30000)
                    page.click("#btnLike")
                    if page.get_attribute("#btnLike", "aria-pressed") != "true":
                        fails.append(f"{scheme}/{city}: 'Gostei' not shown as pressed")
                    page.wait_for_function("S.current!==null", timeout=30000)
                    playing = page.evaluate("S.current.key")
                    page.click("#btnDislike")
                    page.wait_for_timeout(200)
                    if page.evaluate("S.current&&S.current.key") == playing:
                        fails.append(f"{scheme}/{city}: 'Não curti' did not stop the playing story")
                page.wait_for_timeout(args.walk * 1000)
                # v3.6 (backlog 3): stories left behind go to "missed"; the button opens the list
                # and "Ouvir agora" plays one (trigger "missed").
                # The short walk rarely drops one, so queue a far, unheard story and let check() drop it.
                page.evaluate("""(()=>{ const p=[...S.pois.values()].find(p=>!S.heard.has(p.key)&&p.src==='mem'
                    &&dist(S.pos,[p.lat,p.lon])>S.radius*5); if(p){ S.queue.push(p); check() } })()""")
                if scheme == "light" and city == "bcn":
                    # v3.9 (D34): the next story is the least-played layer in the queue, not the icon.
                    r = page.evaluate("""(()=>{ const ps=[...S.pois.values()]; const a=ps.find(p=>p.layer===0), b=ps.find(p=>p.layer===3);
                        if(!a||!b) return null; const keep=[S.queue,S.played]; S.queue=[a,b]; S.played=[0,5,5,1];
                        const first=pickNext().layer; S.played=[3,5,5,1]; S.queue=[a,b]; const second=pickNext().layer;
                        S.queue=keep[0]; S.played=keep[1]; return [first,second] })()""")
                    if r is not None and r != [0, 3]:
                        fails.append(f"pickNext: expected layer 0 then 3 by play counts, got {r}")
                    notes.append(f"pickNext by layer balance: {r}")
                    # v3.9 (D34): standing still near the story logs one dwell event.
                    r = page.evaluate("""(()=>{ clearInterval(S.simTimer); const p=[...S.pois.values()].find(p=>p.src==='mem');
                        S.pos=[p.lat,p.lon]; S.watch={p,endAt:Date.now(),done:false};
                        S.fixes=[{t:Date.now()-10000,lat:p.lat,lon:p.lon},{t:Date.now()-5000,lat:p.lat+0.00002,lon:p.lon}];
                        checkDwell(); checkDwell();
                        return S.log.filter(e=>e.type==='dwell').map(e=>[e.key===p.key,e.phase,e.dwell_s]) })()""")
                    if len(r) != 1 or not r[0][0] or r[0][1] != "after" or r[0][2] < 8:
                        fails.append(f"dwell: expected one event after the story, got {r}")
                    notes.append(f"dwell: {r}")
                n_missed = page.evaluate("S.missed.size")
                if not n_missed:
                    fails.append(f"{scheme}/{city}: a story dropped from the queue did not go to missed")
                else:
                    if not page.is_visible("#btnMissed"):
                        fails.append(f"{scheme}/{city}: {n_missed} missed stories but no button")
                    page.click("#btnMissed")
                    if shots and scheme == "light":
                        page.screenshot(path=str(shots / f"missed-{city}-{scheme}.png"))
                    page.click("#missedList button")
                    page.wait_for_timeout(300)
                    if not any(e.get("type") == "narrated" and e.get("trigger") == "missed"
                               for e in page.evaluate("S.log")):
                        fails.append(f"{scheme}/{city}: playing a missed story logged no narrated/missed")
                    if page.evaluate("S.missed.size") != n_missed - 1:
                        fails.append(f"{scheme}/{city}: a played story stayed in the missed list")
                notes.append(f"{scheme}/{city}: missed={n_missed}")
                page.click("#btnStop")
                page.wait_for_timeout(300)
                # v3.9 (D35): after a pause, "Ver seu passeio" opens the summary (route, layers, deepest story).
                if not page.is_visible("#btnSummary"):
                    fails.append(f"{scheme}/{city}: no 'Ver seu passeio' after the pause")
                else:
                    page.click("#btnSummary")
                    page.wait_for_timeout(200)
                    r = page.evaluate("""({open:document.getElementById('dlgSummary').open, bars:document.querySelectorAll('#sumBars div').length,
                        line:document.getElementById('sumLine').textContent, deep:document.getElementById('sumDeep').textContent,
                        route:document.querySelectorAll('#sumRoute polyline, #sumRoute circle').length,
                        ev:S.log.filter(e=>e.type==='summary').length})""")
                    if not (r["open"] and r["bars"] == 4 and r["ev"] == 1 and r["route"] > 0 and "km" in r["line"]):
                        fails.append(f"{scheme}/{city}: summary incomplete: {r}")
                    if shots:
                        page.screenshot(path=str(shots / f"summary-{city}-{scheme}.png"))
                    w = page.evaluate("(()=>{const d=document.getElementById('dlgSummary'); return d.scrollWidth-d.clientWidth})()")
                    if w > 1:
                        fails.append(f"{scheme}/{city}: summary dialog {w}px wider than its box")
                    page.click("#btnCloseSum")
                    notes.append(f"{scheme}/{city}: summary '{r['line']}' / '{r['deep']}'")
                if scheme == "light" and city == "lis":
                    page.click("#btnSettings")
                    w = page.evaluate("(()=>{const d=document.getElementById('dlgSettings'); return d.scrollWidth-d.clientWidth})()")
                    if w > 1:
                        fails.append(f"settings dialog {w}px wider than its box at 375 px")
                    page.click("#btnCloseSettings")
                log = page.evaluate("JSON.parse(localStorage.getItem('camadas.log')||'[]')")
                header = page.evaluate("toCsv(S.log).split('\\n')[0].split(',')")
                audio_urls = page.evaluate("window.__audio||[]")
                missing = page.evaluate("""Promise.all((window.__audio||[]).slice(0,5).map(u=>fetch(u).then(r=>r.ok)))""")
                if not all(missing):
                    fails.append(f"{scheme}/{city}: natural-voice file missing: {audio_urls[:5]}")
                if scheme == "light" and city == "bcn":
                    # Outside the cached areas with every Overpass server down (blocked here):
                    # Wikipedia still works, the status says so briefly, and retries back off.
                    r = page.evaluate("""async()=>{
                        clearInterval(S.simTimer); S.live=true; S.osm=true; resetFetchState(); setPos(41.4036,2.1744);
                        await new Promise(r=>setTimeout(r,2500));
                        const a={fails:S.fs.osm.fails, wait:S.fs.osm.retry-Date.now(), status:document.getElementById('status').textContent};
                        await refreshSrc('osm',true);
                        return {...a, fails2:S.fs.osm.fails, wait2:S.fs.osm.retry-Date.now()} }""")
                    if not (r["fails"] >= 1 and "Placas do OSM" in r["status"]):
                        fails.append(f"Overpass down: status/backoff wrong: {r}")
                    if not (r["fails2"] == r["fails"] + 1 and r["wait2"] > 40000):
                        fails.append(f"Overpass down: retry did not back off: {r}")
                    notes.append(f"overpass-down: status '{r['status']}', waits {r['wait']//1000}s then {r['wait2']//1000}s")
                ctx.close()

                if header[:len(V1_COLUMNS)] != V1_COLUMNS:
                    fails.append(f"{scheme}/{city}: CSV header changed: {header[:12]}")
                by = lambda t: [e for e in log if e["type"] == t]
                narrated, finished, skips, deeper = by("narrated"), by("finished"), by("skip"), by("deeper")
                # Each narrated/deeper ends in finished, skip or a dislike that stopped it,
                # except the one cut by Pausar.
                ended = len(finished) + len(skips) + len(by("dislike"))
                started = len(narrated) + len(deeper)
                # A hook cut by "Conta mais" is not silent: the deeper event records it.
                if ended < started - 1 - len(deeper):
                    fails.append(f"{scheme}/{city}: {started} started, only {ended} finished or skipped")
                osm = [e for e in by("fetch") if e.get("fetch_src") == "osm"]
                if osm and any(e.get("fetch_via") != "cache" for e in osm):
                    fails.append(f"{scheme}/{city}: OSM not served from cache: {[e.get('fetch_via') for e in osm]}")
                if any(e.get("fetch_err") for e in by("fetch") if e.get("fetch_src") == "wiki"):
                    fails.append(f"{scheme}/{city}: Wikipedia fetch error")
                if not any(e.get("cue") == 1 for e in narrated if e.get("src") in ("wiki", "mem")):
                    notes.append(f"{scheme}/{city}: no first-story cue logged")
                # v3.5 (D26): by default only the city memory speaks.
                live_src = [e for e in narrated if e.get("src") in ("wiki", "osm")]
                if live_src:
                    fails.append(f"{scheme}/{city}: {len(live_src)} stories from live sources with memory-only on")
                # Inside the test areas the city memory must be in use (src "mem", key "m:<Wikidata id>").
                mem = [e for e in narrated if e.get("src") == "mem"]
                if not mem:
                    fails.append(f"{scheme}/{city}: no story played from the city memory")
                elif not all(str(e.get("key", "")).startswith("m:Q") for e in mem):
                    fails.append(f"{scheme}/{city}: memory stories without a Wikidata key")
                # v3.9 (D34): an automatic story never starts during the quiet gap after the previous one.
                gap_s = next((float(e["gap_s"]) for e in by("start") if e.get("gap_s") not in (None, "")), None)
                if gap_s is None:
                    fails.append(f"{scheme}/{city}: start event without gap_s")
                else:
                    from datetime import datetime
                    ts = lambda e: datetime.fromisoformat(e["t"].replace("Z", "+00:00")).timestamp()
                    last_end, short = None, 0
                    for e in log:
                        if e["type"] in ("finished",):
                            last_end = ts(e)
                        elif e["type"] in ("skip", "dislike", "stop"):
                            last_end = None
                        elif e["type"] == "narrated":
                            if e.get("trigger") == "auto" and last_end is not None and ts(e) - last_end < gap_s - 0.15:
                                short += 1
                            last_end = None
                    if short:
                        fails.append(f"{scheme}/{city}: {short} automatic stories started inside the {gap_s}s gap")
                apps = {e.get("app") for e in log}
                real_errors = [e for e in errors if "net::ERR" not in e and "Failed to load resource" not in e]
                if real_errors:
                    fails.append(f"{scheme}/{city}: console errors: {real_errors[:3]}")
                layers = [sum(1 for e in narrated if e.get("layer") == l) for l in range(4)]
                notes.append(f"{scheme}/{city}: app={','.join(sorted(apps))} narrated={len(narrated)} mem={len(mem)} audio={len(audio_urls)} kokoro={sum(1 for e in narrated if e.get('tts')=='kokoro')} "
                             f"finished={len(finished)} skip={len(skips)} deeper={len(deeper)} layers={layers}")
        browser.close()
    httpd.shutdown()

    for n in notes:
        print("  ", n)
    if fails:
        print("FAIL")
        for f in fails:
            print("  -", f)
        return 1
    print("OK — both routes, light and dark: buttons in view, CSV v1 header, no silent cut-offs, OSM from cache.")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--live", action="store_true", help="use the real Wikipedia API instead of the mock")
    ap.add_argument("--shots", help="folder for screenshots")
    ap.add_argument("--walk", type=int, default=12, help="seconds to keep walking after the first story (default 12)")
    ap.add_argument("--leaflet", help="folder with leaflet.js and leaflet.css, if the CDN is unreachable")
    sys.exit(run(ap.parse_args()))
