"""Fetch CC0 / public-domain photos from Openverse for backgrounds. Writes art_src/dl/<key>/<n>.jpg + meta.json.
Usage: python3 -I openverse_fetch.py OUTDIR key="query" ..."""
import sys, json, os, urllib.request, urllib.parse, time
out = sys.argv[1]
H = {"User-Agent": "DrownedHourVN/0.1 (sekrekorporat; free fan VN)"}
for arg in sys.argv[2:]:
    key, q = arg.split("=", 1)
    d = os.path.join(out, key); os.makedirs(d, exist_ok=True)
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "license": "cc0,pdm", "page_size": 20, "aspect_ratio": "wide"})
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30))
    except Exception as e:
        print(key, "search failed", e); continue
    got = []
    for it in r.get("results", []):
        if len(got) >= 4: break
        w, h = it.get("width") or 0, it.get("height") or 0
        if w and w < 1200: continue
        fn = os.path.join(d, f"{len(got)}.jpg")
        try:
            data = urllib.request.urlopen(urllib.request.Request(it["url"], headers=H), timeout=40).read()
            if len(data) < 30000: continue
            open(fn, "wb").write(data)
        except Exception as e:
            continue
        got.append({"file": fn, "title": it.get("title"), "creator": it.get("creator"), "license": it.get("license"),
                    "license_version": it.get("license_version"), "landing": it.get("foreign_landing_url"), "source": it.get("source"), "w": w, "h": h})
    json.dump(got, open(os.path.join(d, "meta.json"), "w"), indent=1)
    print(key, len(got), [g["source"] for g in got]); time.sleep(1)
