#!/usr/bin/env python3
"""Pre-generate the city memory as natural speech with Kokoro (D30).

Every text the app speaks lives in memoria/places/<city>.hooks.json, so the audio can be made once,
offline, and served as static MP3 files: no server and no key in the app. The app plays a file when
it exists and its text has not changed (hash in the manifest), and falls back to the phone's own
voice otherwise.

    python3 scripts/tts.py lis                   # every place with text, pt + en + es
    python3 scripts/tts.py bcn --near-route 40   # only places within 40 m of the simulated route
    python3 scripts/tts.py ui                    # short interface phrases ("Vamos lá." …)
    python3 scripts/tts.py lis --dry-run         # how many files, characters and minutes
    python3 scripts/tts.py bcn --walk balmes --within 60 --langs pt   # places along Balthazar's walk (D28)
    python3 scripts/tts.py bcn --style 2                              # only places already rewritten (D33)

Writes audio/<city>/<lang>/<id>.<part>.mp3 and the manifest audio/<city>.json. Incremental: a file
is regenerated only if its text or the audio format (FORMAT) changed. audio/ is self-contained, so it
can move to its own repo later (AUDIO_BASE in index.html, audio/README.md). Model: Kokoro-82M (Apache 2.0) through kokoro-onnx; the
model files (~350 MB) are downloaded once from the kokoro-onnx GitHub release into
~/.cache/camadas-tts/.

Needs: pip install kokoro-onnx soundfile ; ffmpeg on the PATH.
Speed: about real time on 2 CPU cores (measured in the Claude workspace); faster on an Apple M-series Mac.
"""
import argparse
import json
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACES = ROOT / "memoria" / "places"
AUDIO = ROOT / "audio"
CACHE = Path.home() / ".cache" / "camadas-tts"
MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
MODEL, VOICES = "kokoro-v1.0.onnx", "voices-v1.0.bin"

# One voice per app language. Kokoro has Brazilian Portuguese only (pt-PT would need another model).
VOICE = {"pt": ("pf_dora", "pt-br"), "en": ("af_heart", "en-us"), "es": ("ef_dora", "es")}
# D32 (Balthazar, 2026-12-02): MP3 mono 16 kHz at 16 kb/s, ~2 KB per second of speech (~170 MB for the
# whole memory in three languages). 32 kb/s sounded better but doubles the size; revisit later.
RATE, BITRATE = "16000", "16k"
FORMAT = f"mp3-{BITRATE}"  # stored per file in the manifest; a file in another format is made again

# Must match I18N in index.html (go, cue, cueAnswer, noMore).
UI = {
    "pt": {"go": "Vamos lá.", "cue": "Quer mais? Toque em Conta mais.", "cueAnswer": "A resposta está em Conta mais.",
           "noMore": "Isso é tudo o que a fonte diz sobre este lugar."},
    "en": {"go": "Let's go.", "cue": "Want more? Tap Tell me more.", "cueAnswer": "The answer is behind Tell me more.",
           "noMore": "That is all the source says about this place."},
    "es": {"go": "Vamos allá.", "cue": "¿Quieres más? Toca Cuéntame más.", "cueAnswer": "La respuesta está en Cuéntame más.",
           "noMore": "Eso es todo lo que dice la fuente sobre este lugar."},
}


# Walks to cover first. D28/D31: Balthazar's walk as walked in the pilot (Poble Sec, Ronda de Sant Pau,
# Ronda de Sant Antoni, Pelai, Balmes to Pl. Kennedy); same waypoints as CITY["bcn"]["walk"] in memory.py.
WALKS = {"balmes": [(41.37341, 2.16081), (41.37491, 2.16122), (41.37622, 2.16428), (41.3787, 2.1628),
                    (41.3837, 2.16364), (41.38488, 2.16376), (41.3866, 2.1645), (41.3858, 2.1668),
                    (41.39117, 2.15968), (41.4102, 2.1371)]}


def dist_to_line(p, line):
    import math
    k, c = 111320, math.cos(math.radians(p[0]))
    best = 1e18
    for a, b in zip(line, line[1:]):
        ax, ay, bx, by, px, py = a[1] * k * c, a[0] * k, b[1] * k * c, b[0] * k, p[1] * k * c, p[0] * k
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / ((dx * dx + dy * dy) or 1)))
        best = min(best, math.hypot(px - ax - t * dx, py - ay - t * dy))
    return best


def fnv1a(text):
    """32-bit FNV-1a of the UTF-8 text, as 8 hex digits. Same function as textHash() in index.html."""
    h = 0x811C9DC5
    for b in text.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return f"{h:08x}"


def spoken(h, lang, part):
    """Exactly what the app says for this part (play() in index.html)."""
    t = h[lang]
    if part == "hook":
        return f"{h['title'].get(lang) or h['title'].get('en')}. {t['hook']}"
    return t.get("more", "")


def model():
    CACHE.mkdir(parents=True, exist_ok=True)
    for f in (MODEL, VOICES):
        if not (CACHE / f).exists():
            print(f"downloading {f} …", file=sys.stderr)
            urllib.request.urlretrieve(MODEL_URL + f, CACHE / f)
    from kokoro_onnx import Kokoro
    return Kokoro(str(CACHE / MODEL), str(CACHE / VOICES))


def synth(k, text, lang, out):
    import soundfile as sf
    voice, code = VOICE[lang]
    samples, rate = k.create(text, voice=voice, speed=1.0, lang=code)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        sf.write(tmp.name, samples, rate)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp.name, "-ac", "1", "-ar", RATE,
                        "-b:a", BITRATE, str(out)], check=True)
    return round(len(samples) / rate, 1)


def jobs_for(a):
    if a.city == "ui":
        return [(f"ui/{lang}/{key}.mp3", lang, text, ("ui", lang, key)) for lang in a.langs for key, text in UI[lang].items()]
    facts = {p["id"]: p for p in json.loads((PLACES / f"{a.city}.json").read_text())["places"]}
    hooks = json.loads((PLACES / f"{a.city}.hooks.json").read_text())["places"]
    out = []
    for pid, h in hooks.items():
        if h.get("skip"): continue
        if a.style is not None and h.get("style") != a.style: continue
        if a.near_route is not None and facts.get(pid, {}).get("route_m", 1e9) > a.near_route: continue
        if a.walk:
            f = facts.get(pid)
            if not f or dist_to_line((f["lat"], f["lon"]), WALKS[a.walk]) > a.within: continue
        for lang in a.langs:
            for part in ("hook", "more"):
                text = spoken(h, lang, part)
                if text:
                    out.append((f"{a.city}/{lang}/{pid}.{part}.mp3", lang, text, (pid, lang, part)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("city", choices=["lis", "bcn", "ui"])
    ap.add_argument("--langs", default="pt,en,es", type=lambda s: s.split(","))
    ap.add_argument("--near-route", type=float, default=None, help="only places within this many metres of the simulated route")
    ap.add_argument("--walk", choices=list(WALKS), help="only places near this walk (see WALKS)")
    ap.add_argument("--within", type=float, default=60, help="metres from the walk (with --walk)")
    ap.add_argument("--style", type=int, default=None, help="only places rewritten in this style (D33: 2)")
    ap.add_argument("--limit", type=int, default=0, help="stop after N new files (for a quick try)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    man_path = AUDIO / f"{a.city}.json"
    man = json.loads(man_path.read_text()) if man_path.exists() else {}
    man.update({"model": "Kokoro-82M v1.0 (kokoro-onnx)", "voices": {l: VOICE[l][0] for l in VOICE}, "bitrate": BITRATE, "format": FORMAT})
    items = man.setdefault("items", {})
    jobs = jobs_for(a)
    todo = []
    for rel, lang, text, key in jobs:
        a_id, a_lang, a_part = key
        cur = items.get(a_id, {}).get(a_lang, {}).get(a_part)
        if not (cur and cur["h"] == fnv1a(text) and cur.get("q") == FORMAT and (AUDIO / rel).exists()):
            todo.append((rel, lang, text, key))
    chars = sum(len(t) for _, _, t, _ in todo)
    print(f"{a.city}: {len(jobs)} parts, {len(todo)} to generate, {chars} characters (~{round(chars / 14 / 60)} min of speech)")
    if a.dry_run or not todo:
        return
    k = model()
    t0, done = time.time(), 0
    for rel, lang, text, (a_id, a_lang, a_part) in todo:
        secs = synth(k, text, lang, AUDIO / rel)
        items.setdefault(a_id, {}).setdefault(a_lang, {})[a_part] = {"f": rel, "h": fnv1a(text), "s": secs, "q": FORMAT}
        done += 1
        if done % 10 == 0 or done == len(todo):
            man_path.write_text(json.dumps(man, ensure_ascii=False, indent=0, sort_keys=True) + "\n")  # resumable
            print(f"  {done}/{len(todo)} in {round(time.time() - t0)} s", file=sys.stderr)
        if a.limit and done >= a.limit:
            break
    man_path.write_text(json.dumps(man, ensure_ascii=False, indent=0, sort_keys=True) + "\n")
    print(f"{a.city}: {done} files written; manifest {man_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
