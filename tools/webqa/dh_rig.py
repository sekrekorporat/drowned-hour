"""THE DROWNED HOUR screen rig (round 4, P1 item 8; STANDARD §13.3).

Opens the web build with ?qa=rig at each viewport. The game's rig (game/systems/qarig.rpy) walks every screen in one
launch (title: main, Load, Preferences, About, Help, Lost & Found, Music Room, Credits; in game: say box, choice,
timed choice, bad-end card, skit, claim ticket, end card, History, Save, Load, Preferences, Almanac) and logs per
screen "DH RIG <key> texts=N mincap=C overlaps=K {...}" then "DH QA_READY rig_<key>".
This script takes one shot per screen and writes one line per screen x viewport:
  OK / EXCEPTION / OVERLAP (two text boxes intersect) / SMALL (smallest cap height on the page < 10 px)
The cap height on the page = mincap (source px) x canvas scale (min(W/1280, H/720)). At 390x844 portrait the page shows
the rotate card over the game (tools/web/rotate_hint.html): those lines read ROTATE-CARD (SMALL there by design).

Usage: python3 dh_rig.py BASE_URL OUTDIR RIG_TXT [WxH[:touch] ...]   (default 1280x800 844x390:touch 390x844:touch)
Exit 1 on any EXCEPTION / OVERLAP / missing screen, or SMALL outside the rotate card."""
import json, os, sys, time
from playwright.sync_api import sync_playwright

base, out, rig_txt = sys.argv[1].rstrip("/") + "/", sys.argv[2], sys.argv[3]
views = sys.argv[4:] or ["1280x800", "844x390:touch", "390x844:touch"]
KEYS = ["title_main", "title_load", "title_preferences", "title_about", "title_help", "title_lost_found",
        "title_music_room", "title_credits", "game_dialogue", "game_choice", "game_timed", "game_badend", "game_skit",
        "game_ticket", "game_endcard", "game_history", "game_save", "game_load", "game_preferences", "game_almanac"]
os.makedirs(out, exist_ok=True)
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
TIMEOUT = float(os.environ.get("DH_WEB_TIMEOUT", "900"))
lines, fails = [], 0
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader",
              "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
    for v in views:
        size, touch = v.split(":")[0], v.endswith(":touch")
        w, h = [int(x) for x in size.split("x")]
        scale = min(w / 1280.0, h / 720.0)
        ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=touch, has_touch=touch)
        pg = ctx.new_page()
        logs, arrived = [], {}
        def _log(m, logs=logs, arrived=arrived):
            arrived[len(logs)] = time.time()
            logs.append(m.text)
        pg.on("console", _log)
        pg.on("pageerror", lambda e, logs=logs: logs.append("pageerror %s" % e))
        t0 = time.time()
        pg.goto(base + "?qa=rig&v=%d" % int(t0), wait_until="load", timeout=180000)
        seen, rig, got, bad, done = 0, {}, [], [], False
        while time.time() - t0 < TIMEOUT and not done:
            first, seen = seen, len(logs)
            for i in range(first, seen):
                l = logs[i]
                if "DH RIG " in l:
                    parts = l.split("DH RIG ", 1)[1].split(" ", 4)
                    rig[parts[0]] = parts
                if "DH QA_READY rig_" in l:
                    key = l.split("DH QA_READY rig_")[1].split()[0]
                    got.append(key)
                    time.sleep(max(0.0, arrived.get(i, time.time()) + 1.2 - time.time()))
                    # round 5: 120 s (Playwright's 30 s ran out on the loaded QA machine, 06:3x, and killed the run)
                    pg.screenshot(path=os.path.join(out, "rig_%s_%dx%d.png" % (key, w, h)), timeout=120000)
                if "DH QA_DONE rig" in l:
                    done = True
                if "EXCEPTION" in l:
                    bad.append(l)
            if bad:
                break
            try:
                if pg.locator("text=An exception has occurred").count():
                    bad.append("exception screen on the page")
                    break
            except Exception:
                pass
            time.sleep(0.3)
        rot = False
        try:
            rot = pg.evaluate("(() => { const e = document.getElementById('dh-rotate'); if (!e) return false;"
                              " const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden'; })()")
        except Exception:
            pass
        open(os.path.join(out, "rig_%dx%d.log" % (w, h)), "w").write("\n".join(logs))
        ctx.close()
        tag = "%dx%d%s" % (w, h, " touch" if touch else "")
        for k in KEYS:
            if k not in rig:
                res = "EXCEPTION" if bad else "MISSING"
                lines.append("%-18s %-14s %s%s" % (k, tag, res, ("  " + bad[0][:120]) if bad else ""))
                fails += 1
                continue
            parts = rig[k]
            kv = dict(x.split("=", 1) for x in parts[1:4])
            cap = float(kv.get("mincap", "0")) * scale
            ov = int(kv.get("overlaps", "0"))
            try:
                det = json.loads(parts[4]) if len(parts) > 4 else {}
            except Exception:
                det = {}
            if ov:
                res = "OVERLAP %d (%s)" % (ov, "; ".join(det.get("over", [])[:2]))
                fails += 1
            elif cap < 10.0:
                if rot:
                    res = "ROTATE-CARD (game under it: cap %.1f px, SMALL by design)" % cap
                else:
                    res = "SMALL cap %.1f px (%s)" % (cap, det.get("min", ""))
                    fails += 1
            else:
                res = "OK cap>=%.1f px, %s texts, 0 overlaps" % (cap, kv.get("texts"))
            lines.append("%-18s %-14s %s" % (k, tag, res))
        print("%s: %d/%d screens, %ds%s" % (tag, len([k for k in KEYS if k in rig]), len(KEYS), time.time() - t0,
              " (rotate card shown)" if rot else ""), flush=True)
    br.close()
head = ["# THE DROWNED HOUR screen rig (tools/webqa/dh_rig.py on %s, %s)" % (base, time.strftime("%Y-%m-%d %H:%M")),
        "# one line per screen x viewport: OK / EXCEPTION / OVERLAP / SMALL (cap height on the page < 10 px)"]
open(rig_txt, "w").write("\n".join(head + lines) + "\n")
print("\n".join(lines))
print("rig: %d problem lines" % fails)
sys.exit(1 if fails else 0)
