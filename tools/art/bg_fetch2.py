#!/usr/bin/env python3
"""Round-2 background sources: pre-1910 open-access art from museum APIs (THE DROWNED HOUR, SIDE A 02).

Only institutions whose OWN record states CC0 / open access are used:
  cma  Cleveland Museum of Art open access API (share_license_status == "CC0")
  met  The Met collection API v1.1 (isPublicDomain == true -> Met Open Access, CC0)
(AIC is behind a Cloudflare challenge from this machine, so it is not used.)

  bg_fetch2.py search <slot> "<query>" [more queries...]   -> art_src/dl2/cand/<slot>/ thumbs + cand.json
  bg_fetch2.py sheet <slot>                                  -> art_src/dl2/cand/<slot>_sheet.jpg (labelled)
  bg_fetch2.py get <bg_name> <slot> <src>:<id>               -> art_src/dl2/<bg_name>.jpg + art_src/dl2/sources.json

art_src/dl* is gitignored: the sources are re-downloadable, only the graded game files are committed.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DL = os.path.join(ROOT, "art_src", "dl2")
UA = {"User-Agent": "drowned-hour-bg/1.0 (sekrekorporat@gmail.com)"}
MAX_YEAR = 1910


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def download(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())


def year_of(s):
    import re
    m = re.findall(r"(1[5-9]\d\d)", s or "")
    return max(int(x) for x in m) if m else None


def cma_search(q, limit=40):
    url = ("https://openaccess-api.clevelandart.org/api/artworks/?" +
           urllib.parse.urlencode({"q": q, "cc0": 1, "has_image": 1, "limit": limit}))
    out = []
    for a in get_json(url).get("data", []):
        y = year_of(a.get("creation_date"))
        img = (a.get("images") or {}).get("print") or {}
        if a.get("share_license_status") != "CC0" or not img or (y and y > MAX_YEAR):
            continue
        cr = "; ".join(c.get("description", "") for c in a.get("creators") or [])
        out.append({"src": "cma", "id": str(a["id"]), "title": a["title"], "artist": cr,
                    "date": a.get("creation_date"), "type": a.get("type"),
                    "institution": "Cleveland Museum of Art", "record": a.get("url"),
                    "licence": "CC0 (record: share_license_status CC0, Open Access)",
                    "w": int(img.get("width") or 0), "h": int(img.get("height") or 0),
                    "full": img.get("url"), "thumb": (a["images"].get("web") or {}).get("url")})
    return out


def met_search(q, limit=40):
    url = ("https://collectionapi.metmuseum.org/public/collection/v1.1/search?" +
           urllib.parse.urlencode({"q": q, "hasImages": "true", "limit": limit}))
    d = get_json(url)
    ids = d.get("objectIDs") or [x.get("objectID") for x in d.get("results", []) if isinstance(x, dict)]
    out = []
    for oid in (ids or [])[:limit]:
        try:
            o = get_json(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}")
        except Exception:
            continue
        y = o.get("objectEndDate")
        if not o.get("isPublicDomain") or not o.get("primaryImage") or (y and y > MAX_YEAR):
            continue
        out.append({"src": "met", "id": str(oid), "title": o.get("title"), "artist": o.get("artistDisplayName"),
                    "date": o.get("objectDate"), "type": o.get("classification"),
                    "institution": "The Metropolitan Museum of Art", "record": o.get("objectURL"),
                    "licence": "CC0 (record: isPublicDomain true, Met Open Access)", "w": 0, "h": 0,
                    "full": o.get("primaryImage"), "thumb": o.get("primaryImageSmall")})
    return out


def cmd_search(slot, queries):
    d = os.path.join(DL, "cand", slot)
    os.makedirs(d, exist_ok=True)
    cpath = os.path.join(d, "cand.json")
    cand = json.load(open(cpath)) if os.path.exists(cpath) else {}
    for q in queries:
        src, _, qq = q.partition(":") if q.split(":")[0] in ("cma", "met") else ("cma", "", q)
        try:
            res = cma_search(qq) if src == "cma" else met_search(qq)
        except Exception as e:
            print("search failed", q, e)
            continue
        for a in res:
            key = f"{a['src']}:{a['id']}"
            if key in cand:
                continue
            tp = os.path.join(d, key.replace(":", "_") + ".jpg")
            try:
                download(a["thumb"], tp)
            except Exception:
                continue
            cand[key] = a
            print(key, a["w"], "x", a["h"], "|", a["date"], "|", a["type"], "|", (a["title"] or "")[:60], "|", (a["artist"] or "")[:40])
    json.dump(cand, open(cpath, "w"), indent=1)
    print(len(cand), "candidates for", slot)


def cmd_sheet(slot):
    d = os.path.join(DL, "cand", slot)
    files = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    out = os.path.join(DL, "cand", f"{slot}_sheet.jpg")
    subprocess.run(["montage", "-label", "%t"] + [os.path.join(d, f) for f in files] +
                   ["-tile", "6x", "-geometry", "300x200+3+3", "-pointsize", "11", out], check=True)
    print(out, len(files))


def cmd_get(name, slot, key):
    cand = json.load(open(os.path.join(DL, "cand", slot, "cand.json")))
    a = cand[key]
    os.makedirs(DL, exist_ok=True)
    p = os.path.join(DL, f"{name}.jpg")
    download(a["full"], p)
    w, h = subprocess.run(["identify", "-format", "%w %h", p], capture_output=True, text=True).stdout.split()
    a["w"], a["h"] = int(w), int(h)
    sp = os.path.join(DL, "sources.json")
    src = json.load(open(sp)) if os.path.exists(sp) else {}
    src[name] = dict(a, key=key)
    json.dump(src, open(sp, "w"), indent=1)
    print(name, key, w, "x", h, a["title"], "|", a["artist"], "|", a["date"])
    if int(w) < 1920:
        print("WARNING: source narrower than 1920 px")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "search":
        cmd_search(sys.argv[2], sys.argv[3:])
    elif c == "sheet":
        cmd_sheet(sys.argv[2])
    elif c == "get":
        cmd_get(sys.argv[2], sys.argv[3], sys.argv[4])
