"""THE DROWNED HOUR web QA: open the Ren'Py web build at URL?qa=MARK&path=PATH in headless Chromium (Playwright on the
system Chromium, SwiftShader), wait for the game's own console line "DH QA_READY MARK" (the QA harness stops skipping
there and shows the frame for real), then save a screenshot. One browser for all views.

Usage: python3 dh_web.py BASE_URL OUTDIR VIEW [VIEW ...]
  VIEW = mark:path:WxH[:mobile]   e.g. title::1280x800  sp1:main_ione:1280x800  dialogue:main_ione:390x844:mobile
Writes OUTDIR/<mark>_<W>x<H>.png and OUTDIR/<mark>_<W>x<H>.log (console). Exit 1 if any view timed out."""
import os, sys, time
from playwright.sync_api import sync_playwright

base, out = sys.argv[1].rstrip("/") + "/", sys.argv[2]
views = sys.argv[3:]
os.makedirs(out, exist_ok=True)
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
TIMEOUT = float(os.environ.get("DH_WEB_TIMEOUT", "420"))
bad = 0
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader",
              "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
    for v in views:
        parts = v.split(":")
        mark, path, size = parts[0], parts[1], parts[2]
        mobile = len(parts) > 3 and parts[3] == "mobile"
        w, h = [int(x) for x in size.split("x")]
        ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
        pg = ctx.new_page()
        logs = []
        pg.on("console", lambda m: logs.append("[%s] %s" % (m.type, m.text)))
        pg.on("pageerror", lambda e: logs.append("[pageerror] %s" % e))
        url = base + "?qa=" + mark + ("&path=" + path if path else "")
        t0 = time.time()
        pg.goto(url, wait_until="load", timeout=180000)
        ok = False
        while time.time() - t0 < TIMEOUT:
            if any(("DH QA_READY " + mark) in l for l in logs):
                ok = True
                break
            if any("EXCEPTION" in l for l in logs):
                break
            time.sleep(2)
        time.sleep(4 if ok else 0)  # let the frame finish drawing (SwiftShader runs at a few fps)
        name = "%s_%dx%d" % (mark, w, h)
        pg.screenshot(path=os.path.join(out, name + ".png"))
        open(os.path.join(out, name + ".log"), "w").write("\n".join(logs))
        print(name, "OK" if ok else "TIMEOUT", round(time.time() - t0), "s", flush=True)
        bad += 0 if ok else 1
        ctx.close()
    br.close()
sys.exit(1 if bad else 0)
