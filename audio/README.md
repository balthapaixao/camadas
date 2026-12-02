# audio/

Pre-generated natural voice (Kokoro, D30) for everything the app speaks. Made by `scripts/tts.py`; never edit by hand.

- `<city>.json` / `ui.json`: manifest. Per place, language and part (`hook`, `more`): file `f`, text hash `h` (FNV-1a, the app plays a file only if the text it is about to speak has the same hash), length `s` in seconds, format `q`.
- `<city>/<lang>/<id>.<part>.mp3`, `ui/<lang>/<key>.mp3`.
- Format (D32): MP3 mono 16 kHz, 16 kb/s. Changing `FORMAT` in `scripts/tts.py` makes every file again.

## Moving it to its own repository (D32: maybe later)
1. Copy this folder to the root of a new repo (e.g. `camadas-audio`) with GitHub Pages on.
2. In `index.html` set `AUDIO_BASE = "/camadas-audio/"` (same `balthapaixao.github.io` origin, so no CORS setup).
3. Point `AUDIO` in `scripts/tts.py` at a clone of that repo; delete `audio/` here.
In that repo the history can be squashed after each full regeneration, so it does not grow.
