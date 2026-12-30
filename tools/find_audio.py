#!/usr/bin/env python3
"""Search Openverse (includes Freesound) and download music or sound effects.
python3 tools/find_audio.py sfx "rain"
python3 tools/find_audio.py music "calm piano" --count 5
"""
import argparse, json, pathlib, re, sys, urllib.parse, urllib.request

p = argparse.ArgumentParser()
p.add_argument("kind", choices=["sfx", "music"])
p.add_argument("query")
p.add_argument("--count", type=int, default=3)
a = p.parse_args()

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "video-workspace/1.0"})
    return urllib.request.urlopen(req, timeout=30).read()

# Only licences that allow commercial use and editing (suits monetised videos)
params = {"q": a.query, "license_type": "commercial,modification", "page_size": a.count,
          "category": "sound_effect" if a.kind == "sfx" else "music"}
try:
    results = json.loads(get("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(params)))["results"]
except Exception as e:
    sys.exit(f"Search failed: {e}")
if not results:
    sys.exit("Nothing found. Try a simpler word.")

out = pathlib.Path(__file__).resolve().parent.parent / "assets" / a.kind
out.mkdir(parents=True, exist_ok=True)
for r in results:
    name = re.sub(r"[^\w-]+", "-", r.get("title") or "audio")[:40] + "-" + r["id"][:8]
    ext = r.get("filetype") or "mp3"
    try:
        (out / f"{name}.{ext}").write_bytes(get(r["url"]))
    except Exception as e:
        print("Skipped", name, e); continue
    with open(out / "CREDITS.md", "a", encoding="utf-8") as f:
        f.write(f"- {name}.{ext}: {r.get('attribution') or r.get('foreign_landing_url')}\n")
    print("Saved", out / f"{name}.{ext}", "| licence:", r.get("license"))
