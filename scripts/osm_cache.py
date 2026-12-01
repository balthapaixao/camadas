"""Baixa do Overpass os marcos históricos (placas, memoriais, azulejos...) das áreas de teste
e grava osm/<cidade>.json, que o app usa no lugar do Overpass ao vivo dentro dessas áreas.

Uso (na raiz do repo, só biblioteca padrão):
    python3 scripts/osm_cache.py            # as duas cidades
    python3 scripts/osm_cache.py --city bcn # só uma
    git add osm && git commit -m "osm-cache" && git push

Os servidores públicos do Overpass andam sobrecarregados (502/504). Por isso o script:
- divide cada área em blocos pequenos (consulta leve, menos chance de timeout);
- tenta cada bloco em vários servidores, com espera crescente entre as tentativas;
- guarda cada bloco pronto em osm/.blocos/ e, se você rodar de novo, continua de onde parou;
- só grava osm/<cidade>.json quando todos os blocos da cidade chegaram.

As caixas precisam ser iguais a OSM_CACHE_BOXES no index.html. Sem os arquivos, o app usa o Overpass ao vivo.
"""
import argparse
import json
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BOXES = {  # s, w, n, e
    "lis": (38.700, -9.150, 38.722, -9.120),  # Baixa, Chiado, Alfama, Mouraria, Castelo
    "bcn": (41.374, 2.158, 41.396, 2.192),    # Gòtic, Born, Raval, Eixample baixo
}
ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]
KEEP = {"name", "inscription", "description", "historic", "memorial", "wikipedia", "wikidata"}
LANGS = ("pt", "es", "ca", "en")
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "osm"
PARTS_DIR = OUT_DIR / ".blocos"
ENDPOINT_OVERRIDE = None  # --servidor


def keep_tag(k):
    if k in KEEP:
        return True
    base, _, lang = k.partition(":")
    return base in ("name", "inscription", "description") and lang in LANGS


def tiles(box, n):
    s, w, nn, e = box
    dlat, dlon = (nn - s) / n, (e - w) / n
    for i in range(n):
        for j in range(n):
            yield i, j, (round(s + i * dlat, 6), round(w + j * dlon, 6),
                         round(s + (i + 1) * dlat, 6), round(w + (j + 1) * dlon, 6))


def build_query(bb):
    b = ",".join(str(x) for x in bb)
    return (f'[out:json][timeout:25];('
            f'node({b})["historic"~"^(memorial|plaque|monument|wayside_shrine|tile|ruins|archaeological_site|building)$"];'
            f'node({b})["memorial"="plaque"];);out body;')


def fetch_tile(bb, attempts, log):
    data = urllib.parse.urlencode({"data": build_query(bb)}).encode()
    order = [ENDPOINT_OVERRIDE] if ENDPOINT_OVERRIDE else ENDPOINTS[:]
    random.shuffle(order)  # espalha a carga; nenhum servidor é sempre o primeiro
    for a in range(attempts):
        ep = order[a % len(order)]
        host = urllib.parse.urlparse(ep).netloc
        wait = 0
        try:
            req = urllib.request.Request(ep, data=data, headers={
                "User-Agent": "camadas-osm-cache/2 (github.com/balthapaixao/camadas)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                j = json.load(r)
            remark = j.get("remark", "")
            if "runtime error" in remark or "timed out" in remark:
                raise RuntimeError(remark[:120])  # o servidor devolve 200 com resultado incompleto
            return host, j
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After") or 0)
            log(f"    {host}: HTTP {e.code}")
        except Exception as e:  # noqa: BLE001
            log(f"    {host}: {str(e)[:100]}")
        if a < attempts - 1:
            # uma volta rápida pelos servidores; depois, espera crescente (5, 10, 20… até 60 s)
            wait = max(wait, min(5 * 2 ** (a // len(order)), 60)) + random.uniform(0, 3)
            time.sleep(wait)
    return None, None


def run_city(city, n, attempts):
    box = BOXES[city]
    PARTS_DIR.mkdir(parents=True, exist_ok=True)
    elements, hosts, osm_base, missing = {}, set(), None, []
    total = n * n
    for i, j, bb in tiles(box, n):
        part = PARTS_DIR / f"{city}_{n}_{i}_{j}.json"
        label = f"{city} bloco {i * n + j + 1}/{total}"
        if part.exists():
            doc = json.loads(part.read_text(encoding="utf-8"))
            print(f"  {label}: já baixado ({len(doc['elements'])} nós)")
        else:
            print(f"  {label}: baixando…", flush=True)
            host, res = fetch_tile(bb, attempts, lambda m: print(m, flush=True))
            if res is None:
                print(f"  {label}: FALHOU depois de {attempts} tentativas")
                missing.append(label)
                continue
            doc = {"host": host, "osm_base": (res.get("osm3s") or {}).get("timestamp_osm_base"),
                   "elements": res.get("elements", [])}
            part.write_text(json.dumps(doc), encoding="utf-8")
            print(f"  {label}: ok via {host} ({len(doc['elements'])} nós)")
        hosts.add(doc["host"])
        osm_base = max(filter(None, [osm_base, doc.get("osm_base")]), default=None)
        for e in doc["elements"]:
            elements[e["id"]] = e
    if missing:
        print(f"{city}: faltam {len(missing)} de {total} blocos. Rode de novo daqui a pouco; "
              f"os blocos prontos ficam guardados em osm/.blocos/.")
        return False
    els = sorted(({"id": e["id"], "lat": round(e["lat"], 6), "lon": round(e["lon"], 6),
                   "tags": {k: v for k, v in (e.get("tags") or {}).items() if keep_tag(k)}}
                  for e in elements.values()), key=lambda e: e["id"])
    out = {
        "source": "© OpenStreetMap contributors, ODbL. Via Overpass " + ", ".join(sorted(hosts)),
        "osm_base": osm_base,
        "box": box,
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "elements": els,
    }
    path = OUT_DIR / f"{city}.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    with_text = sum(1 for e in els if any(k.startswith(("inscription", "description")) for k in e["tags"]))
    print(f"{city}: {len(els)} nós, {with_text} com texto -> {path.relative_to(ROOT)}")
    for p in PARTS_DIR.glob(f"{city}_{n}_*.json"):
        p.unlink()
    return True


def main():
    global ENDPOINT_OVERRIDE
    ap = argparse.ArgumentParser(description="Gera osm/<cidade>.json para o app Camadas.")
    ap.add_argument("--city", choices=sorted(BOXES), action="append", help="cidade (padrão: todas)")
    ap.add_argument("--blocos", type=int, default=3, help="divide cada lado em N (padrão 3 → 9 blocos)")
    ap.add_argument("--tentativas", type=int, default=8, help="tentativas por bloco (padrão 8)")
    ap.add_argument("--servidor", help="usar só este endpoint do Overpass")
    a = ap.parse_args()
    ENDPOINT_OVERRIDE = a.servidor
    results = [run_city(c, a.blocos, a.tentativas) for c in (a.city or sorted(BOXES))]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
