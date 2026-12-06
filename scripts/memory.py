#!/usr/bin/env python3
"""City memory pipeline, split into batches so several people and AI tools can work in parallel.

    collect <city>          gather every geotagged Wikipedia place in the city's test box, in all
                            source languages, merged by Wikidata; layers from summed 30-day views.
                            Writes memoria/places/<city>.json (keeps "excluded" and the hooks).   [network]
    plan <city> [--size N]  split the places that have no text yet into batches of N (default 20),
                            nearest to the simulated route first. Writes memoria/places/batches/<city>-NN.todo.json
    sources <batch>         fetch the intro of every place of a batch in every language it exists in.
                            Writes memoria/places/sources/<batch>.json — the ONLY material the writer
                            may use, and what the reviewer checks against.                        [network]
    check [files...]        validate hooks files (default: every city file and every batch).
    merge <city>            fold reviewed-or-not batch files into memoria/places/<city>.hooks.json and
                            delete the merged batch files. Run on one branch at a time.
    rewrite-plan <city>     backlog 16 / D33: split places that already have text but not the
                            conversational style (no "style": 2) into rewrite batches <city>-rNNN,
                            nearest to the city's walk first. The todo file carries the current text.
                            Rewrite batches replace the existing entries at merge.
    status [city]           table of batches: todo / sourced / written.

The writing itself is done by a person or an AI following the skill `memory-batch`.
Python 3.9+, standard library only. Network commands need https access to *.wikipedia.org
(a normal laptop terminal, Cursor, Codex with internet; not every sandbox has it).
"""
import argparse
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACES = ROOT / "memoria" / "places"
BATCHES = PLACES / "batches"
SOURCES = PLACES / "sources"
UA = "Camadas/0.1 (city memory collector; https://github.com/balthapaixao/camadas)"

# Kept in step with index.html (OSM_CACHE_BOXES, CITIES) and tools/collect.html.
CITY = {
    "lis": {"box": [38.700, -9.150, 38.722, -9.120], "langs": ["pt", "en", "es", "ca"],
            "route": [[38.7075, -9.1364], [38.7087, -9.1366], [38.7098, -9.1334], [38.7118, -9.1301],
                      [38.7124, -9.1300], [38.7139, -9.1335]],
            "anchors": {"pt": ["Praça do Comércio", "Sé de Lisboa"]}},
    "bcn": {"box": [41.374, 2.158, 41.396, 2.192], "langs": ["ca", "es", "en", "pt"],
            "route": [[41.3870, 2.1701], [41.3852, 2.1730], [41.3840, 2.1762], [41.3841, 2.1775],
                      [41.3837, 2.1820], [41.3855, 2.1838]],
            "anchors": {"es": ["Catedral de Barcelona", "Basílica de Santa María del Mar"]},
            # Balthazar's walk (D28) as walked in the pilot (dados/2026-12-02_…): Poble Sec, Ronda de
            # Sant Pau, Ronda de Sant Antoni, Pelai, Balmes to Pl. Kennedy. Approximate waypoints.
            "walk": [[41.37341, 2.16081], [41.37491, 2.16122], [41.37622, 2.16428], [41.3787, 2.1628],
                     [41.3837, 2.16364], [41.38488, 2.16376], [41.3866, 2.1645], [41.3858, 2.1668],
                     [41.39117, 2.15968], [41.4102, 2.1371]],
            # Balthazar's second walk (dados/2026-12-06_…): Paral·lel, Raval, lower Gòtic, back by Sant Antoni Abat.
            "raval": [[41.3724, 2.1605], [41.3748, 2.1626], [41.3748, 2.1700], [41.3757, 2.1708], [41.3786, 2.1738],
                      [41.3812, 2.1754], [41.3822, 2.1766], [41.3828, 2.1750], [41.3831, 2.1744], [41.3827, 2.1741],
                      [41.3818, 2.1733], [41.3808, 2.1715], [41.3803, 2.1701], [41.3797, 2.1682], [41.3786, 2.1658],
                      [41.3766, 2.1627], [41.3744, 2.1625]]},
}
STYLE = 2  # D33: conversational, no closing question (skill memory-batch, "Rewrite")
UI_LANGS = ["en", "pt", "es"]
HOOK_MAX, MORE_MAX = 200, 300
SKIP_TYPES = re.compile(r"^(city|adm|country|state|region|continent|globe|railwaystation)")
NOT_PLACE = re.compile(r"^(L\d+ |Línia \d|Línea \d|Line \d|Linha |Metro de|Metro of|Metropolitano|Bombardeig|Bombardeo|Bombing of|Bombardeamento)", re.I)
NOT_PLACE_TITLE = re.compile(r"^(Portugal|Lisboa|Lisbon|Lisbonne|Barcelona|Barcelone|Catalunya|Cataluña|Catalonia|Espanya|España|Spain|Espanha)$|regic|derail|descarril|atentado|atemptat|attack|massacre|massacr|incêndio|incendio|incendi |fire of|terramoto|terremoto|earthquake", re.I)


# ---------- network ----------
def api(lang, params, tries=7):
    q = {"format": "json", "formatversion": "2", "maxlag": "5", **params}
    url = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                j = json.load(r)
            if "error" not in j:
                return j
        except Exception:
            pass
        time.sleep(1.5 * (i + 1))  # search answers "too busy" in bursts
    raise RuntimeError(f"Wikipedia {lang} did not answer: {params}")


def dist_to_route(p, route):
    k, c = 111320, math.cos(math.radians(p[0]))
    best = math.inf
    for a, b in zip(route, route[1:]):
        ax, ay, bx, by = a[1] * k * c, a[0] * k, b[1] * k * c, b[0] * k
        px, py = p[1] * k * c, p[0] * k
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy or 1
        t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
    return best


# ---------- files ----------
def load(path, default=None):
    return json.loads(Path(path).read_text()) if Path(path).exists() else default


def save(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


def facts_path(city): return PLACES / f"{city}.json"
def hooks_path(city): return PLACES / f"{city}.hooks.json"


def written_ids(city):
    ids = set((load(hooks_path(city), {}) or {}).get("places", {}))
    for f in BATCHES.glob(f"{city}-*.hooks.json"):
        ids |= set(load(f, {}).get("places", {}))
    return ids


# ---------- commands ----------
def cmd_collect(a):
    C = CITY[a.city]
    s, w, n, e = C["box"]
    centres = [(s + (n - s) * (i + .5) / 3, w + (e - w) * (j + .5) / 3) for i in range(3) for j in range(3)]
    old = load(facts_path(a.city), {}) or {}
    excluded = old.get("excluded", {})
    by_lang = {}
    for lang in C["langs"]:
        pages = {}
        for la, lo in centres:
            j = api(lang, {"action": "query", "list": "geosearch", "gscoord": f"{la}|{lo}", "gsradius": 1000,
                           "gslimit": 500, "gsprop": "type|dim"})
            for g in j.get("query", {}).get("geosearch", []):
                if not (s <= g["lat"] <= n and w <= g["lon"] <= e): continue
                t = g.get("type") or ""
                if SKIP_TYPES.match(t) or t == "event" or (g.get("dim") or 0) >= 10000: continue
                if NOT_PLACE.match(g["title"]) or NOT_PLACE_TITLE.search(g["title"]): continue
                pages[g["pageid"]] = {"title": g["title"], "lat": g["lat"], "lon": g["lon"], "views": 0, "qid": ""}
        ids = list(pages)
        for i in range(0, len(ids), 50):
            cont = {}
            while True:
                j = api(lang, {"action": "query", "pageids": "|".join(map(str, ids[i:i + 50])),
                               "prop": "pageprops|pageviews", "ppprop": "wikibase_item", "pvipdays": 30, **cont})
                for pg in j.get("query", {}).get("pages", []):
                    p = pages.get(pg["pageid"])
                    if not p: continue
                    if pg.get("pageprops", {}).get("wikibase_item"): p["qid"] = pg["pageprops"]["wikibase_item"]
                    if pg.get("pageviews"): p["views"] = sum(v or 0 for v in pg["pageviews"].values())
                cont = j.get("continue")
                if not cont: break
        by_lang[lang] = pages
        print(f"  {a.city} {lang}: {len(pages)} articles", file=sys.stderr)
    places = {}
    for lang in C["langs"]:
        for pid, p in by_lang[lang].items():
            key = p["qid"] or f"{lang}:{pid}"
            q = places.setdefault(key, {"id": key, "lat": p["lat"], "lon": p["lon"], "titles": {}, "views": {}, "total": 0, "_top": -1})
            q["titles"][lang] = p["title"]; q["views"][lang] = p["views"]; q["total"] += p["views"]
            if p["views"] > q["_top"]: q["_top"], q["lat"], q["lon"] = p["views"], p["lat"], p["lon"]
    lst = sorted((p for p in places.values() if p["id"] not in excluded), key=lambda p: -p["total"])
    tot = [p["total"] for p in lst] or [0]
    q = lambda f: tot[min(len(tot) - 1, int(len(tot) * f))]
    th = [q(.02), q(.10), q(.35)]
    for lang, titles in C["anchors"].items():
        for t in titles:
            m = next((p for p in lst if p["titles"].get(lang) == t), None)
            if m and m["total"] < th[0]: th[0] = m["total"]
    th = [max(1, round(x)) for x in th]
    for p in lst:
        p.pop("_top")
        p["lat"], p["lon"] = round(p["lat"], 5), round(p["lon"], 5)
        p["layer"] = 0 if p["total"] >= th[0] else 1 if p["total"] >= th[1] else 2 if p["total"] >= th[2] else 3
        p["route_m"] = round(dist_to_route([p["lat"], p["lon"]], C["route"]))
    out = {"city": a.city, "built": time.strftime("%Y-%m-%d"),
           "source": "scripts/memory.py collect: Wikipedia geosearch in " + ", ".join(C["langs"]) + "; merged by Wikidata item; total = summed 30-day pageviews",
           "coverage": "every geotagged article in the box", "box": C["box"], "langs": C["langs"],
           "thresholds_total_views_30d": th, "articles_per_lang": {l: len(by_lang[l]) for l in C["langs"]},
           "places_in_box": len(lst), "excluded": excluded, "places": lst}
    # Places that already have text are never dropped: if this run did not find them (search too busy,
    # title changed), keep their previous facts so the app keeps playing them.
    ids = {p["id"] for p in lst}
    kept = [p for p in old.get("places", []) if p["id"] in written_ids(a.city) and p["id"] not in ids]
    if kept:
        print(f"  note: kept {len(kept)} written places this run did not find: {[p['id'] for p in kept][:5]}", file=sys.stderr)
        lst += kept
        out["places_in_box"] = len(lst)
    save(facts_path(a.city), out)
    print(f"{a.city}: {len(lst)} places, layers {[sum(p['layer'] == l for p in lst) for l in range(4)]}, thresholds {th}")


def cmd_plan(a):
    facts = load(facts_path(a.city))
    if not facts: sys.exit(f"no {facts_path(a.city)}; run collect first")
    done = written_ids(a.city)
    planned = set()
    for f in BATCHES.glob(f"{a.city}-*.todo.json"):
        planned |= {p["id"] for p in load(f)["places"]}
    todo = [p for p in facts["places"] if p["id"] not in done and p["id"] not in planned
            and p["id"] not in facts.get("excluded", {})]
    todo.sort(key=lambda p: (p.get("route_m", 9e9), -p["total"]))
    nums = [int(m.group(1)) for f in BATCHES.glob(f"{a.city}-*.json") if (m := re.search(r"-(\d+)\.", f.name))]
    start = max(nums, default=0) + 1
    made = 0
    for i in range(0, len(todo), a.size):
        if a.max and made >= a.max: break
        name = f"{a.city}-{start + made:03d}"
        chunk = todo[i:i + a.size]
        save(BATCHES / f"{name}.todo.json", {"batch": name, "city": a.city, "places": [
            {"id": p["id"], "titles": p["titles"], "layer": p["layer"], "route_m": p.get("route_m"), "lat": p["lat"], "lon": p["lon"]}
            for p in chunk]})
        made += 1
    print(f"{a.city}: {len(todo)} places without text; {made} new batches of up to {a.size} in {BATCHES.relative_to(ROOT)}")


def cmd_rewrite_plan(a):
    facts = load(facts_path(a.city))
    hooks = load(hooks_path(a.city))["places"]
    planned = set()
    for f in BATCHES.glob(f"{a.city}-r*.todo.json"):
        planned |= {p["id"] for p in load(f)["places"]}
    src = {}
    for f in SOURCES.glob(f"{a.city}-*.json"):
        for pid in load(f).get("places", {}): src[pid] = f.name
    byid = {p["id"]: p for p in facts["places"]}
    # --along route: the participant-session route (D29, D34) instead of Balthazar's walk.
    walk = CITY[a.city]["route"] if a.along == "route" else CITY[a.city].get(a.along) or CITY[a.city]["route"]
    todo = [pid for pid, h in hooks.items() if not h.get("skip") and h.get("style") != STYLE
            and pid not in planned and pid in byid]
    if a.within:
        todo = [pid for pid in todo if dist_to_route((byid[pid]["lat"], byid[pid]["lon"]), walk) <= a.within]
    todo.sort(key=lambda pid: (round(dist_to_route((byid[pid]["lat"], byid[pid]["lon"]), walk)), -byid[pid]["total"]))
    nums = [int(m.group(1)) for f in BATCHES.glob(f"{a.city}-r*.json") if (m := re.search(r"-r(\d+)\.", f.name))]
    # ponytail: merge deletes batch files, so numbering restarts after a merge; pass --start (next free number, see git log) until merge keeps a record
    start = a.start or max(nums, default=0) + 1
    made = 0
    for i in range(0, len(todo), a.size):
        if a.max and made >= a.max: break
        name = f"{a.city}-r{start + made:03d}"
        save(BATCHES / f"{name}.todo.json", {"batch": name, "city": a.city, "rewrite": True, "places": [
            {"id": pid, "walk_m": round(dist_to_route((byid[pid]["lat"], byid[pid]["lon"]), walk)), "layer": byid[pid]["layer"],
             "sources_file": src.get(pid), "current": hooks[pid]} for pid in todo[i:i + a.size]]})
        made += 1
    print(f"{a.city}: {len(todo)} places to rewrite; {made} new rewrite batches of up to {a.size} in {BATCHES.relative_to(ROOT)}")


def cmd_sources(a):
    todo = load(BATCHES / f"{a.batch}.todo.json")
    if not todo: sys.exit(f"no batch {a.batch}")
    out = {"batch": a.batch, "fetched": time.strftime("%Y-%m-%d"), "sentences": a.sentences, "places": {}}
    for p in todo["places"]:
        texts = {}
        for lang, title in p["titles"].items():
            j = api(lang, {"action": "query", "prop": "extracts", "titles": title, "explaintext": 1,
                           "exsentences": a.sentences, "exsectionformat": "plain"})
            pages = j.get("query", {}).get("pages", [])
            ext = (pages[0].get("extract") if pages else "") or ""
            texts[lang] = {"title": title, "url": f"https://{lang}.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")),
                           "text": re.sub(r"\s+", " ", ext).strip()}
        out["places"][p["id"]] = texts
        sizes = ", ".join("%s %d" % (l, len(t["text"])) for l, t in texts.items())
        print(f"  {p['id']}: {sizes}", file=sys.stderr)
    save(SOURCES / f"{a.batch}.json", out)
    print(f"{a.batch}: sources for {len(out['places'])} places → {(SOURCES / (a.batch + '.json')).relative_to(ROOT)}")


def check_hooks(path, facts_ids, seen):
    errs = []
    d = load(path)
    if not isinstance(d, dict) or not isinstance(d.get("places"), dict):
        return [f"{path.name}: needs an object with 'places'"]
    rewrite = re.search(r"-r\d+\.hooks\.json$", path.name) is not None
    for pid, h in d["places"].items():
        where = f"{path.name} {pid}"
        # a rewrite batch replaces an entry of the city's main file (merge requires it there); only batch-to-batch overlap is an error
        if pid in seen and not (rewrite and "-" not in seen[pid]): errs.append(f"{where}: also in {seen[pid]}")
        seen[pid] = path.name
        if facts_ids is not None and pid not in facts_ids: errs.append(f"{where}: not in the city's places file")
        if h.get("skip"):
            continue  # "skip": "<reason>" (thin source, not a place, wrong coordinates) is a valid outcome
        for lang in UI_LANGS:
            t = h.get(lang) or {}
            if not t.get("hook"): errs.append(f"{where}: no {lang}.hook")
            elif len(t["hook"]) > HOOK_MAX: errs.append(f"{where}: {lang}.hook {len(t['hook'])} > {HOOK_MAX} chars")
            if t.get("more") and len(t["more"]) > MORE_MAX: errs.append(f"{where}: {lang}.more {len(t['more'])} > {MORE_MAX} chars")
            if not (h.get("title") or {}).get(lang): errs.append(f"{where}: no title.{lang}")
            for k in ("hook", "more"):
                if re.search(r"!|\[|TODO|[Ll]orem ipsum", t.get(k) or ""): errs.append(f"{where}: {lang}.{k} has '!', brackets or a placeholder")
        if not h.get("sources"): errs.append(f"{where}: no sources")
        if h.get("style") == STYLE:
            for lang in UI_LANGS:
                if (h.get(lang) or {}).get("hook", "").rstrip().endswith("?"):
                    errs.append(f"{where}: style {STYLE}: {lang}.hook must not end with a question (D33)")
        if h.get("care") and h.get("en", {}).get("hook", "").rstrip().endswith("?"):
            errs.append(f"{where}: sensitive place (care) must not end its hook with a question")
    return errs


def cmd_check(a):
    files = [Path(f) for f in a.files] or sorted(PLACES.glob("*.hooks.json")) + sorted(BATCHES.glob("*.hooks.json"))
    errs, seen = [], {}
    for f in files:
        city = f.name.split(".")[0].split("-")[0]
        facts = load(facts_path(city))
        errs += check_hooks(f, {p["id"] for p in facts["places"]} if facts else None, seen)
    for e in errs: print("  -", e)
    print(("FAIL" if errs else "OK") + f" — {len(files)} file(s), {len(seen)} places")
    return 1 if errs else 0


def cmd_merge(a):
    main = load(hooks_path(a.city))
    merged = []
    for f in sorted(BATCHES.glob(f"{a.city}-*.hooks.json")):
        if cmd_check(argparse.Namespace(files=[str(f)])): sys.exit(f"fix {f.name} first")
        b = load(f)
        rewrite = re.search(r"-r\d+\.hooks\.json$", f.name) is not None
        for pid, h in b["places"].items():
            if rewrite:
                if pid not in main["places"]: sys.exit(f"{pid} from rewrite batch {f.name} is not in {hooks_path(a.city).name}")
            elif pid in main["places"]: sys.exit(f"{pid} from {f.name} is already in {hooks_path(a.city).name}")
            main["places"][pid] = h
        merged.append(f)
    main["reviewed"] = False if merged else main.get("reviewed", False)
    save(hooks_path(a.city), main)
    for f in merged:
        f.unlink()
        for extra in (BATCHES / f.name.replace(".hooks.json", ".todo.json"),):
            if extra.exists(): extra.unlink()
    print(f"{a.city}: merged {len(merged)} batch(es); {len(main['places'])} places with text")


def cmd_status(a):
    cities = [a.city] if a.city else list(CITY)
    for c in cities:
        facts = load(facts_path(c), {}) or {}
        print(f"{c}: {len(facts.get('places', []))} places in {facts_path(c).name}, {len(written_ids(c))} with text")
        for f in sorted(BATCHES.glob(f"{c}-*.todo.json")):
            name = f.name.replace(".todo.json", "")
            state = "written" if (BATCHES / f"{name}.hooks.json").exists() else "sourced" if (SOURCES / f"{name}.json").exists() else "todo"
            print(f"  {name}: {len(load(f)['places'])} places, {state}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("collect"); p.add_argument("city", choices=CITY); p.set_defaults(f=cmd_collect)
    p = sp.add_parser("plan"); p.add_argument("city", choices=CITY); p.add_argument("--size", type=int, default=20)
    p.add_argument("--max", type=int, default=0, help="create at most N batches"); p.set_defaults(f=cmd_plan)
    p = sp.add_parser("sources"); p.add_argument("batch"); p.add_argument("--sentences", type=int, default=8); p.set_defaults(f=cmd_sources)
    p = sp.add_parser("check"); p.add_argument("files", nargs="*"); p.set_defaults(f=cmd_check)
    p = sp.add_parser("rewrite-plan"); p.add_argument("city", choices=CITY); p.add_argument("--size", type=int, default=20)
    p.add_argument("--max", type=int, default=0)
    p.add_argument("--start", type=int, default=0, help="first batch number (needed after a merge removed earlier batches)")
    p.add_argument("--along", choices=["walk", "route", "raval"], default="walk", help="order by Balthazar's walk (default), the session route, or the 2026-12-06 Raval walk")
    p.add_argument("--within", type=int, default=0, help="only places within N metres of that line"); p.set_defaults(f=cmd_rewrite_plan)
    p = sp.add_parser("merge"); p.add_argument("city", choices=CITY); p.set_defaults(f=cmd_merge)
    p = sp.add_parser("status"); p.add_argument("city", nargs="?", choices=CITY); p.set_defaults(f=cmd_status)
    a = ap.parse_args()
    sys.exit(a.f(a) or 0)


if __name__ == "__main__":
    main()
