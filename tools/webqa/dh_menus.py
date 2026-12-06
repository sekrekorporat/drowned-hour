"""THE DROWNED HOUR web menu check (round 3, MUST 1): open the web build as a TOUCH phone (844x390 landscape) with
?qa=menus. The game's QA harness then walks every game-menu screen in one launch (History, Save, Load, Preferences,
Lost & Found, Music Room, Credits, Almanac when it exists) and logs "DH QA_READY menu_<key>" for each and
"DH QA_DONE menus" at the end. This script saves one screenshot per screen and exits 1 if the page shows a Ren'Py
exception, logs EXCEPTION, misses a screen, or times out. One browser, one page load (~3-6 min under SwiftShader).

Usage: python3 dh_menus.py BASE_URL OUTDIR [WxH]      (default 844x390, touch + mobile)
Writes OUTDIR/menu_<key>_<W>x<H>.png, OUTDIR/menus_<W>x<H>.log; prints one line per screen and a summary."""
import os, sys, time
from playwright.sync_api import sync_playwright

base, out = sys.argv[1].rstrip("/") + "/", sys.argv[2]
size = sys.argv[3] if len(sys.argv) > 3 else "844x390"
w, h = [int(x) for x in size.split("x")]
need = ["history", "save", "load", "preferences", "lost_found", "music_room", "credits"]
os.makedirs(out, exist_ok=True)
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
TIMEOUT = float(os.environ.get("DH_WEB_TIMEOUT", "720"))
got, logs, bad = [], [], []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader",
              "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    arrived = {}   # log index -> wall time it reached us (shots are timed from arrival, not from when we read it)
    def _log(m):
        arrived[len(logs)] = time.time()
        logs.append("[%s] %s" % (m.type, m.text))
    pg.on("console", _log)
    pg.on("pageerror", lambda e: logs.append("[pageerror] %s" % e))
    t0 = time.time()
    pg.goto(base + "?qa=menus", wait_until="load", timeout=180000)
    seen = 0
    done = False
    while time.time() - t0 < TIMEOUT:
        first = seen
        new = logs[seen:]
        seen = len(logs)
        ready = [i for i in range(first, seen) if "DH QA_READY menu_" in logs[i]]
        for i in range(first, seen):
            l = logs[i]
            if "DH QA_READY menu_" in l:
                key = l.split("DH QA_READY menu_")[1].split()[0].strip("'\"")
                got.append(key)
                if i != ready[-1]:
                    # a newer screen is already up: a shot now would show that one under this name (round 3 bug)
                    print("menu_%s ok %ds (opened; no shot, the next screen was already up)" % (key, time.time() - t0), flush=True)
                    continue
                time.sleep(max(0.0, arrived.get(i, time.time()) + 1.0 - time.time()))  # the screen holds ~5 s after READY
                pg.screenshot(path=os.path.join(out, "menu_%s_%dx%d.png" % (key, w, h)))
                late = time.time() - arrived.get(i, time.time())
                print("menu_%s ok %ds (shot %.1f s after READY%s)" % (key, time.time() - t0, late,
                      "; may show the next screen" if late > 5.0 else ""), flush=True)
            if "DH QA_DONE menus" in l:
                done = True
            if "EXCEPTION" in l:
                bad.append(l)
        if done or bad:
            break
        try:
            if pg.locator("text=An exception has occurred").count():
                bad.append("exception screen on the page")
                pg.screenshot(path=os.path.join(out, "menu_EXCEPTION_%dx%d.png" % (w, h)))
                break
        except Exception:
            pass
        time.sleep(0.3)
    open(os.path.join(out, "menus_%dx%d.log" % (w, h)), "w").write("\n".join(logs))
    br.close()
missing = [k for k in need if k not in got]
stems = [l for l in logs if "QA_STEMS" in l]
print("screens: %d/%d opened%s" % (len(got), len(need) + (1 if "almanac" in got else 0),
      (" · missing: " + " ".join(missing)) if missing else ""))
if stems:
    print(stems[-1])
if bad:
    print("FAIL:", bad[0])
if not done:
    print("FAIL: no QA_DONE (timeout %ds)" % TIMEOUT)
sys.exit(1 if (bad or missing or not done) else 0)
