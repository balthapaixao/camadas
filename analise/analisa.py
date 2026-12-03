"""Analisa os CSVs exportados pelo Camadas e aplica os critérios de docs/field-test-plan.pt.md.

Uso:
    python analise/analisa.py dados/*.csv

Só usa a biblioteca padrão. Lê CSVs da v1 e da v2 (colunas novas ausentes viram vazio).
As taxas são calculadas por pessoa e depois resumidas pela mediana, porque cada
participante gera 20–40 narrações e não queremos que um falante muito ativo decida sozinho.
"""
import csv
import sys
from collections import defaultdict
from statistics import median

LAYERS = [0, 1, 2, 3]


def load(paths):
    rows = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                r["_file"] = p
                rows.append(r)
    return rows


def city_of(r):
    if r.get("city"):
        return r["city"]
    m = r.get("mode", "")
    return m if m in ("lis", "bcn") else "?"


def person_of(r):
    return r.get("tester") or r.get("session") or r["_file"]


def layer_of(r):
    try:
        return int(r.get("layer", ""))
    except ValueError:
        return None


def per_person(rows):
    """{(city, person): {layer: {narrated, finished, like, dislike, skip, deeper}}} + toggles."""
    stats = defaultdict(lambda: {l: defaultdict(int) for l in LAYERS})
    toggles_off = defaultdict(set)
    last = {}  # (session, key) -> último evento da história, para separar o fim do gancho do fim do "Conta mais"
    for r in rows:
        if r.get("mode") not in ("here", "lis", "bcn"):
            continue
        key = (city_of(r), person_of(r))
        t = r.get("type")
        l = layer_of(r)
        if t == "layer_toggle":
            # a coluna "layer" do toggle vem em extra; "on" diz o estado final
            lay = r.get("layer")
            if lay != "" and r.get("on") in ("false", "False", "0"):
                toggles_off[key].add(int(lay))
            elif lay != "":
                toggles_off[key].discard(int(lay))
            continue
        if l is None:
            continue
        # marcos do OSM sem texto contam à parte (has_text=0)
        if r.get("src") == "osm" and r.get("has_text") == "0":
            l = "3sem_texto"
            stats[key].setdefault(l, defaultdict(int))
        # v3.9: "dwell" (parou perto da história) e "missed" contam à parte e não mudam o "último evento"
        # da história (um dwell durante o gancho não pode esconder o finished que vem depois).
        if t in ("dwell", "missed"):
            stats[key][l][t] += 1
            continue
        story = (r.get("session"), r.get("key"))
        prev, last[story] = last.get(story), t
        # "finished" conta para "até o fim" só quando fecha o gancho (narrated). Um "Conta mais" ouvido até
        # o fim também gera "finished"; somá-los dava taxas acima de 100% (piloto de 2026-12-02).
        if t == "finished" and prev != "narrated":
            continue
        if t in ("narrated", "finished", "like", "dislike", "skip", "deeper"):
            stats[key][l][t] += 1
    return stats, toggles_off


def rate(a, b):
    return a / b if b else None


def fmt(x, pct=True):
    if x is None:
        return "  –  "
    return f"{x*100:5.0f}%" if pct else f"{x:5.2f}"


def summarize(stats, toggles_off):
    cities = sorted({c for c, _ in stats})
    report = {}
    for c in cities:
        people = [k for k in stats if k[0] == c]
        print(f"\n=== {c}  ({len(people)} pessoas) ===")
        print("camada  ouvidas  até_fim  pulou  gostei-não_curti/ouvidas  quero_mais  parou_perto  perdidas  (medianas por pessoa; perdidas = total)")
        report[c] = {}
        layer_keys = LAYERS + ["3sem_texto"]
        for l in layer_keys:
            fins, skips, nets, deeps, dwells, ns = [], [], [], [], [], []
            for k in people:
                s = stats[k].get(l)
                if not s:
                    continue
                n = s["narrated"]
                ns.append(n)
                if n == 0:
                    continue
                fins.append(rate(s["finished"], n))
                skips.append(rate(s["skip"], n))
                nets.append(rate(s["like"] - s["dislike"], n))
                deeps.append(rate(s["deeper"], n))
                dwells.append(rate(s["dwell"], n))
            if not ns or sum(ns) == 0:
                continue
            m = lambda xs: median(xs) if xs else None
            missed = sum(stats[k][l]["missed"] for k in people if stats[k].get(l))
            report[c][l] = dict(n=sum(ns), fin=m(fins), skip=m(skips), net=m(nets), deep=m(deeps), dwell=m(dwells), missed=missed)
            print(f"{str(l):>10}  {sum(ns):5d}  {fmt(m(fins))}  {fmt(m(skips))}  {fmt(m(nets)):>18}  {fmt(m(deeps)):>10}  {fmt(m(dwells)):>11}  {missed:8d}")
        off = defaultdict(int)
        for k in people:
            for l in toggles_off.get(k, ()):
                off[l] += 1
        print("camadas desligadas no fim da sessão (nº de pessoas):", dict(off) or "nenhuma")
        report[c]["_off"] = dict(off)
    return report


def criteria(report):
    """Critérios quantitativos do PLANO-TESTE.md. Os de entrevista entram à mão."""
    print("\n=== Critérios do log (os da entrevista são preenchidos à mão em docs/field-test-plan.pt.md) ===")
    for c, rep in report.items():
        deep = [rep.get(2), rep.get(3)]
        top = [rep.get(0), rep.get(1)]
        deep = [d for d in deep if d]
        top = [t for t in top if t]
        if not deep or not top:
            print(f"{c}: dados insuficientes")
            continue
        avg = lambda xs, k: sum((x[k] or 0) for x in xs) / len(xs)
        fin_gap = avg(deep, "fin") - avg(top, "fin")
        net_deep = avg(deep, "net")
        print(f"{c}: conclusão camadas 2–3 menos 0–1 = {fin_gap*100:+.0f} p.p. (meta ≥ −10) ; "
              f"saldo gostei 2–3 = {net_deep*100:+.0f}% (meta > 0)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rows = load(sys.argv[1:])
    stats, toggles = per_person(rows)
    criteria(summarize(stats, toggles))
