#!/usr/bin/env python3
"""Round-5 background sources (THE DROWNED HOUR, SIDE A 05: lighthouse_lamp, market_low_water): the round-2 fetcher, pointed at art_src/dl5/.

Same rules as bg_fetch2.py (reused, not copied): pre-1910 works only, and only from institutions whose OWN record
states CC0 / open access (Cleveland Museum of Art `share_license_status` CC0, The Met `isPublicDomain` true).

  bg_fetch3.py search <slot> "<query>" ["met:<query>" ...]  -> art_src/dl5/cand/<slot>/ thumbs + cand.json
  bg_fetch3.py sheet <slot>                                  -> art_src/dl5/cand/<slot>_sheet.jpg
  bg_fetch3.py get <bg_name> <slot> <src>:<id>               -> art_src/dl5/<bg_name>.jpg + art_src/dl5/sources.json
  bg_fetch3.py check                                         -> re-reads every record in sources.json and prints
                                                                the licence field as the institution states it today

art_src/dl* is gitignored: sources are re-downloadable; only the graded game files are committed.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bg_fetch2 as F                                     # noqa: E402

F.DL = os.path.join(F.ROOT, "art_src", "dl5")


def cmd_check():
    src = json.load(open(os.path.join(F.DL, "sources.json")))
    for name, a in sorted(src.items()):
        try:
            if a["src"] == "cma":
                r = F.get_json(f"https://openaccess-api.clevelandart.org/api/artworks/{a['id']}").get("data", {})
                print(name, a["key"], "share_license_status =", r.get("share_license_status"), "| date", r.get("creation_date"))
            else:
                r = F.get_json(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{a['id']}")
                print(name, a["key"], "isPublicDomain =", r.get("isPublicDomain"), "| date", r.get("objectDate"))
        except Exception as e:                            # report, never hide a failed check
            print(name, a.get("key"), "CHECK FAILED:", e)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "search":
        F.cmd_search(sys.argv[2], sys.argv[3:])
    elif c == "sheet":
        F.cmd_sheet(sys.argv[2])
    elif c == "get":
        F.cmd_get(sys.argv[2], sys.argv[3], sys.argv[4])
    elif c == "check":
        cmd_check()
