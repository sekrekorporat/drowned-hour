"""Open a Ren'Py web build in headless Chromium (Playwright, system Chromium), wait for the game to draw, optionally
click/press, and save screenshots. Usage: shot.py URL OUT.png [W H] [--wait S] [--keys "Return,Return"] [--log LOG]"""
import sys, time, argparse, os
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument("url"); ap.add_argument("out"); ap.add_argument("--w", type=int, default=1280)
ap.add_argument("--h", type=int, default=800); ap.add_argument("--wait", type=float, default=90); ap.add_argument("--keys", default="")
ap.add_argument("--clicks", type=int, default=0); ap.add_argument("--after", type=float, default=6); ap.add_argument("--log", default="")
ap.add_argument("--mobile", action="store_true")
a = ap.parse_args()
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
logs = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
              "--autoplay-policy=no-user-gesture-required"])
    ctx = br.new_context(viewport={"width": a.w, "height": a.h}, device_scale_factor=1, is_mobile=a.mobile, has_touch=a.mobile)
    pg = ctx.new_page()
    pg.on("console", lambda m: logs.append(f"[{m.type}] {m.text}"))
    pg.on("pageerror", lambda e: logs.append(f"[pageerror] {e}"))
    pg.goto(a.url, wait_until="load", timeout=120000)
    t0 = time.time()
    # wait until the Ren'Py canvas exists and the presplash/status overlay is gone
    while time.time() - t0 < a.wait:
        st = pg.evaluate("""() => { const c = document.querySelector('canvas'); const s = document.getElementById('statusDiv') || document.getElementById('status');
            return {canvas: !!c, w: c ? c.width : 0, status: s ? (s.innerText||'').slice(0,80) : '', vis: s ? getComputedStyle(s).display : ''}; }""")
        if any("RENPY_READY" in l for l in logs): break
        time.sleep(2)
    time.sleep(a.after)
    for i in range(a.clicks):
        pg.mouse.click(a.w // 2, a.h // 2); time.sleep(2.5)
    for k in [k for k in a.keys.split(",") if k]:
        pg.keyboard.press(k); time.sleep(2.5)
    time.sleep(2)
    pg.screenshot(path=a.out)
    print("status", st, "elapsed", round(time.time() - t0))
    br.close()
if a.log: open(a.log, "w").write("\n".join(logs))
print("\n".join(logs[-15:]))
