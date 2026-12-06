"""Per-line timing probe for the phone smoke (round 5, P3 item 5): how long does one tap take to advance one say line?
Opens BASE?qa=smoke at WxH (touch), starts the game, then advances N lines three ways and logs each line's time:
  tap     = page.touchscreen.tap at the picture's middle (what dh_smoke.py does)
  click   = page.mouse.click at the same point
  key     = keyboard Enter
Usage: python3 tap_probe.py BASE OUT.txt [WxH] [N]"""
import json, os, sys, time
from playwright.sync_api import sync_playwright

base, outp = sys.argv[1].rstrip("/") + "/", sys.argv[2]
size = sys.argv[3] if len(sys.argv) > 3 else "844x390"
N = int(sys.argv[4]) if len(sys.argv) > 4 else 8
w, h = [int(x) for x in size.split("x")]
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
logs, rows = [], []

def st():
    for l in reversed(logs):
        if l.startswith("DH SMOKE "):
            try:
                return json.loads(l[9:])
            except Exception:
                return {}
    return {}

def say(s):
    ts = [t for t in s.get("texts", []) if t[2] > 300 and len(t[0]) > 12]
    return max(ts, key=lambda t: len(t[0]))[0] if ts else None

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader",
              "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.on("console", lambda m: logs.append(m.text))
    t0 = time.time()
    pg.goto(base + "?qa=smoke&v=%d" % int(t0), wait_until="load", timeout=180000)
    while time.time() - t0 < 400:
        s = st()
        if s.get("main_menu") and any(t[0] == "Start" for t in s.get("texts", [])):
            break
        pg.wait_for_timeout(500)
    rows.append("title after %.1fs" % (time.time() - t0))
    r = pg.evaluate("(() => { const c = document.querySelector('canvas'); const b = c.getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; })()")
    sc = min(r[2] / 1280.0, r[3] / 720.0)
    xy = lambda x, y: (r[0] + (r[2] - 1280 * sc) / 2 + x * sc, r[1] + (r[3] - 720 * sc) / 2 + y * sc)
    s = st(); st_ = [t for t in s["texts"] if t[0] == "Start"][0]
    pg.touchscreen.tap(*xy(st_[1], st_[2]))
    t1 = time.time()
    while time.time() - t1 < 90 and not say(st()):
        pg.wait_for_timeout(300)
    rows.append("first say line after %.1fs: %r" % (time.time() - t1, (say(st()) or "")[:50]))
    for how in ("tap", "click", "key"):
        for k in range(N):
            before = say(st())
            tt = time.time()
            if how == "tap":
                pg.touchscreen.tap(*xy(640, 330))
            elif how == "click":
                pg.mouse.click(*xy(640, 330))
            else:
                pg.keyboard.press("Enter")
            call = time.time() - tt
            while time.time() - tt < 30:
                now = say(st())
                if now and now != before:
                    break
                pg.wait_for_timeout(100)
            rows.append("%-5s line %d: call %.2fs, line changed after %.2fs%s" % (how, k + 1, call, time.time() - tt,
                        "" if (say(st()) != before) else "  (NO CHANGE in 30s)"))
            print(rows[-1], flush=True)
            pg.wait_for_timeout(600)
    br.close()
open(outp, "w").write("\n".join(rows) + "\n")
