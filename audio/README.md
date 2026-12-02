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

## Generating on the Mac (D32)
Run in the macOS Terminal, not inside a Claude sandbox (the sandbox kills a job after 3 minutes). Kokoro made 6× real time in the Claude desktop VM on this Mac (4 cores); natively it should be at least as fast. The whole memory is ~24 h of speech, so ~4 h.

```bash
cd ~/Desktop/baltha/study/codes.nosync/camadas
git switch main && git pull                      # after the rewrite batches are merged
python3.12 -m venv .venv-tts && source .venv-tts/bin/activate   # onnxruntime on Apple silicon: Python 3.11–3.14 only (brew install python@3.12)
pip install kokoro-onnx soundfile                # once; ffmpeg: brew install ffmpeg
caffeinate -i python3 scripts/tts.py bcn --style 2   # only rewritten places (D33); drop --style 2 for all
caffeinate -i python3 scripts/tts.py lis --style 2
git switch -c balthazar/audio-<date> && git add audio && git commit -m "audio: <what>" && git push -u origin HEAD
```
Incremental and resumable: stop with Ctrl-C at any time, run again later, only missing or changed files are made. The model (~350 MB) downloads once into `~/.cache/camadas-tts/`.
