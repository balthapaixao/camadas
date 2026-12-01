"""Baixa do Overpass os marcos históricos (placas, memoriais, azulejos...) das áreas de teste
e grava osm/<cidade>.json, que o app usa no lugar do Overpass ao vivo dentro dessas áreas.

Uso (na raiz do repo, só biblioteca padrão):
    python3 scripts/osm_cache.py && git add osm && git commit -m "osm-cache" && git push
Rode de novo se mudar as caixas ou antes de cada rodada de teste. As caixas precisam ser iguais a
OSM_CACHE_BOXES no index.html. Sem os arquivos, o app usa o Overpass ao vivo.
"""
import json
import sys
import time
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
]
KEEP = {"name", "inscription", "description", "historic", "memorial", "wikipedia", "wikidata"}
LANGS = ("pt", "es", "ca", "en")


def keep_tag(k):
    if k in KEEP:
        return True
    base, _, lang = k.partition(":")
    return base in ("name", "inscription", "description") and lang in LANGS


def query(box):
    bb = ",".join(str(x) for x in box)
    q = (f'[out:json][timeout:90];('
         f'node({bb})["historic"~"^(memorial|plaque|monument|wayside_shrine|tile|ruins|archaeological_site|building)$"];'
         f'node({bb})["memorial"="plaque"];);out body;')
    data = urllib.parse.urlencode({"data": q}).encode()
    last = None
    for attempt in range(6):
        ep = ENDPOINTS[attempt % len(ENDPOINTS)]
        try:
            req = urllib.request.Request(ep, data=data, headers={"User-Agent": "camadas-osm-cache (github.com/balthapaixao/camadas)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return ep, json.load(r)
        except Exception as e:  # noqa: BLE001
            last = f"{ep}: {e}"
            print("falhou", last, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise SystemExit(f"Overpass indisponível: {last}")


def main():
    out_dir = Path(__file__).resolve().parent.parent / "osm"
    out_dir.mkdir(exist_ok=True)
    for city, box in BOXES.items():
        ep, j = query(box)
        els = [
            {"id": e["id"], "lat": round(e["lat"], 6), "lon": round(e["lon"], 6),
             "tags": {k: v for k, v in (e.get("tags") or {}).items() if keep_tag(k)}}
            for e in j.get("elements", [])
        ]
        els.sort(key=lambda e: e["id"])
        doc = {
            "source": "© OpenStreetMap contributors, ODbL. Via Overpass " + urllib.parse.urlparse(ep).netloc,
            "osm_base": (j.get("osm3s") or {}).get("timestamp_osm_base"),
            "box": box,
            "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "elements": els,
        }
        path = out_dir / f"{city}.json"
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=0), encoding="utf-8")
        with_text = sum(1 for e in els if any(k.startswith(("inscription", "description")) for k in e["tags"]))
        print(f"{city}: {len(els)} nós, {with_text} com texto -> {path}")


if __name__ == "__main__":
    main()
