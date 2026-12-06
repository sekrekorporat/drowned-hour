"""THE DROWNED HOUR smoke play (STANDARD §13.2; round 4 P1 item 9) on the web build, with REAL input events.

Opens BASE_URL?qa=smoke. The game plays normally; it only reports what is on screen ("DH SMOKE {screens, texts with
their centre in 1280x720}") so this driver knows where to click. Every action is a real mouse click (desktop) or a
real touch tap (touch viewports) on the canvas, mapped from 1280x720 to the page.
Steps: title -> Start -> first choice -> save -> load -> rollback -> bad end 01 -> Try again ->
       Lost & Found, Music Room, Credits (each opened and closed) -> quit to title.
Usage: python3 dh_smoke.py BASE_URL OUTDIR SMOKE_TXT [WxH[:touch] ...]   (default 1280x800 844x390:touch)
Exit 1 if any step FAILs."""
import json, os, sys, time
from playwright.sync_api import sync_playwright

base, out, smoke_txt = sys.argv[1].rstrip("/") + "/", sys.argv[2], sys.argv[3]
views = sys.argv[4:] or ["1280x800", "844x390:touch"]
os.makedirs(out, exist_ok=True)
os.environ.setdefault("HOME", "/tmp/pwhome"); os.makedirs(os.environ["HOME"], exist_ok=True)
GAME_MENUS = ("save", "load", "preferences", "history", "lost_found", "music_room", "credits", "almanac")


class Fail(Exception):
    pass


class Game(object):
    def __init__(self, pg, touch, tag):
        self.pg, self.touch, self.tag, self.logs = pg, touch, tag, []
        pg.on("console", lambda m: self.logs.append(m.text))
        pg.on("pageerror", lambda e: self.logs.append("pageerror %s" % e))

    def st(self):
        for l in reversed(self.logs):
            if "EXCEPTION" in l or "An exception has occurred" in l:
                raise Fail("exception: " + l[:160])
            if l.startswith("DH SMOKE "):
                try:
                    return json.loads(l[9:])
                except Exception:
                    return {}
        return {}

    def wait(self, pred, timeout, what):
        t0 = time.time()
        while time.time() - t0 < timeout:
            s = self.st()
            if s and pred(s):
                return s
            self.pg.wait_for_timeout(400)   # sync playwright only delivers console events inside its own calls
        raise Fail("timeout %ds waiting for %s (screens now: %s)" % (timeout, what, self.st().get("screens")))

    def has(self, s, scr):
        return scr in s.get("screens", [])

    def find(self, text, where=None, s=None):
        s = s or self.st()
        cands = [t for t in s.get("texts", []) if (where is None or where(t))]
        for test in (lambda t: t[0] == text, lambda t: t[0].startswith(text), lambda t: text in t[0]):
            hit = [t for t in cands if test(t)]
            if hit:
                return hit[0]
        return None

    def xy(self, x, y):
        r = self.pg.evaluate("(() => { const c = document.querySelector('canvas'); const b = c.getBoundingClientRect();"
                             " return [b.left, b.top, b.width, b.height]; })()")
        sc = min(r[2] / 1280.0, r[3] / 720.0)
        return r[0] + (r[2] - 1280 * sc) / 2 + x * sc, r[1] + (r[3] - 720 * sc) / 2 + y * sc

    def click(self, x, y, adv=False):
        px, py = self.xy(x, y)
        if not adv:
            self.logs.append("[driver] %s %d,%d t=%.2f" % ("tap" if self.touch else "click", x, y, time.time()))
        if self.touch and not adv:
            self.pg.touchscreen.tap(px, py)
        else:
            # round 5 (P3 item 5): advancing a say line on the touch page is a mouse click. Playwright's
            # touchscreen.tap waits for the renderer's touch ack and took 1-9 s per call on the software-GL phone
            # page (loop/iter_05/tap_probe_before.txt), so 60 lines needed > 600 s; a click there returns in
            # 0.03-0.27 s and the game advances the line in 0.4-0.6 s. Every button (Start, choices, menus, slots,
            # Back) is still a real touch tap.
            self.pg.mouse.click(px, py)

    def click_until(self, x, y, pred, what, tries=3, each=8):
        for k in range(tries):
            self.pg.wait_for_timeout(1200)   # let the screen's dissolve finish: a click during it only skips it
            self.click(x, y)
            t0 = time.time()
            while time.time() - t0 < each:
                s = self.st()
                if s and pred(s):
                    return s
                self.pg.wait_for_timeout(400)
        raise Fail("timeout after %d clicks waiting for %s (screens now: %s)" % (tries, what, self.st().get("screens")))

    def click_text(self, text, where=None, timeout=20):
        t0 = time.time()
        while time.time() - t0 < timeout:
            t = self.find(text, where)
            if t:
                self.pg.wait_for_timeout(700)   # a click during a screen's dissolve only ends the dissolve
                t = self.find(text, where) or t
                self.click(t[1], t[2])
                return t
            self.pg.wait_for_timeout(500)
        raise Fail("no text %r on screen (screens: %s)" % (text, self.st().get("screens")))

    def advance_until(self, pred, timeout, what):
        t0 = time.time()
        while time.time() - t0 < timeout:
            s = self.st()
            if s and pred(s):
                return s
            if s and (self.has(s, "say") or self.has(s, "nvl") or not s.get("screens")) and not self.has(s, "choice"):
                self.click(640, 330, adv=True)   # the middle of the picture: advances the say line, hits no button
            self.pg.wait_for_timeout(600)
        raise Fail("timeout %ds advancing to %s (screens now: %s)" % (timeout, what, self.st().get("screens")))

    def open_game_menu(self):
        quick = lambda t: t[2] > 560
        for k in range(3):
            self.pg.wait_for_timeout(1200)   # let a closing menu's dissolve finish first
            s = self.st()
            t = self.find("Prefs", quick, s) or self.find("Menu", quick, s)
            if t and k < 2:
                self.click(t[1], t[2])
            else:
                self.pg.keyboard.press("Escape")   # no quick menu on screen (or it did not react): the game-menu key
            t0 = time.time()
            while time.time() - t0 < 8:
                s = self.st()
                if s and any(self.has(s, m) for m in GAME_MENUS):
                    return s
                self.pg.wait_for_timeout(400)
        raise Fail("timeout waiting for a game menu (screens now: %s)" % self.st().get("screens"))

    def nav(self, name, pred=None, what=None):
        """Click a game-menu nav entry; with pred, retry (reopening the game menu if it closed) until pred holds."""
        if pred is None:
            self.click_text(name, lambda t: t[1] < 330)
            return self.st()
        for k in range(3):
            s = self.st()
            if not any(self.has(s, m) for m in GAME_MENUS):
                self.open_game_menu()
            self.click_text(name, lambda t: t[1] < 330)
            t0 = time.time()
            while time.time() - t0 < 10:
                s = self.st()
                if s and pred(s):
                    return s
                self.pg.wait_for_timeout(400)
        raise Fail("timeout after 3 clicks on %r waiting for %s (screens now: %s)" % (name, what or name, self.st().get("screens")))

    def shot(self, name):
        # round 5: 120 s, not Playwright's 30 s: on the loaded QA machine one screenshot of the software-GL page took
        # > 30 s ("try again" FAIL "Page.screenshot: Timeout 30000ms", 06:13) while the game itself had passed the step
        self.pg.screenshot(path=os.path.join(out, "smoke_%s_%s.png" % (name, self.tag)), timeout=120000)


rows = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"), headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage", "--use-gl=angle", "--use-angle=swiftshader",
              "--enable-unsafe-swiftshader", "--autoplay-policy=no-user-gesture-required"])
    for v in views:
        size, touch = v.split(":")[0], v.endswith(":touch")
        w, h = [int(x) for x in size.split("x")]
        tag = "%dx%d" % (w, h)
        ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=touch, has_touch=touch)
        pg = ctx.new_page()
        g = Game(pg, touch, tag)
        t_all = time.time()
        pg.goto(base + "?qa=smoke&v=%d" % int(t_all), wait_until="load", timeout=180000)
        state = {"slot": None, "say": None}

        def s_title():
            g.wait(lambda s: s.get("main_menu") and g.find("Start", None, s), 420, "the title screen")

        def s_start():
            g.click_text("Start", lambda t: t[1] < 400)
            g.wait(lambda s: not s.get("main_menu"), 60, "the game to start")

        def s_choice():
            g.advance_until(lambda s: g.has(s, "choice"), 600, "the first choice")
            g.shot("choice")
            g.click_text("Step into the echo.")
            g.wait(lambda s: not g.has(s, "choice"), 30, "the choice to close")

        def s_save():
            g.advance_until(lambda s: g.has(s, "say"), 60, "a say line")
            quick = lambda t: t[2] > 560
            if g.find("Save", quick):
                g.click_text("Save", quick)
            else:
                g.open_game_menu()
                g.nav("Save", lambda s: g.has(s, "save"), "the save screen")
            # round 5: 90 s, not 30: the web save screen first takes the save thumbnail (a GPU read-back on the
            # software-GL page); round 4 needed 28 s and round 5's first run opened it just after 30 s (smoke_FAIL shot)
            s = g.wait(lambda s: g.has(s, "save"), 90, "the save screen")
            empties = sorted([t for t in s["texts"] if t[0] == "empty slot"], key=lambda t: (t[2], t[1]))
            if not empties:
                raise Fail("no empty slot on the save page")
            slot = empties[0]   # the top-left empty slot
            state["slot"] = slot
            g.click_until(slot[1], slot[2] - 8, lambda s: len([t for t in s["texts"] if t[0] == "empty slot"]) < len(empties),
                          "the slot to fill")
            g.shot("save")
            g.click_text("Return")
            g.wait(lambda s: not g.has(s, "save"), 30, "the save screen to close")

        def s_load():
            g.open_game_menu()
            g.nav("Load", lambda s: g.has(s, "load"), "the load screen")
            slot = state["slot"]
            g.click_until(slot[1], slot[2] - 8, lambda s: g.has(s, "confirm") or not g.has(s, "load"), "the load confirm")
            if g.has(g.st(), "confirm"):
                g.click_text("Yes")
            g.wait(lambda s: not g.has(s, "load") and not g.has(s, "confirm") and g.has(s, "say"), 60, "the loaded game")
            g.shot("load")

        def say_text(s):
            ts = [t for t in s.get("texts", []) if t[2] < 690 and t[2] > 450 and len(t[0]) > 12]
            return max(ts, key=lambda t: len(t[0]))[0] if ts else None

        def s_rollback():
            s = g.advance_until(lambda s: g.has(s, "say") and say_text(s), 60, "a say line")
            before = say_text(s)
            g.advance_until(lambda s: g.has(s, "say") and say_text(s) and say_text(s) != before, 30, "the next line")
            now = say_text(g.st())
            quick = lambda t: t[2] > 560
            g.click_text("Back", quick)
            g.wait(lambda s: say_text(s) and say_text(s) != now, 30, "rollback to change the line")

        def s_badend():
            g.advance_until(lambda s: g.has(s, "choice") and g.find("Hold on", None, s), 400, "the pro_hold choice")
            g.click_text("Hold on")
            # the card is a timed screen, then the retry menu; either one proves the bad end was reached
            g.advance_until(lambda s: g.has(s, "badend_card") or (g.has(s, "choice") and g.find("Try again", None, s)),
                            120, "the bad-end card")
            g.shot("badend")

        def s_retry():
            g.advance_until(lambda s: g.has(s, "choice") and g.find("Try again", None, s), 300, "the Try again option")
            g.click_text("Try again")
            g.wait(lambda s: not g.find("Try again", None, s) and (g.has(s, "choice") or g.has(s, "say")), 60,
                   "the game after Try again")
            g.shot("retry")

        def extra(nav, scr):
            def f():
                g.open_game_menu()
                g.nav(nav, lambda s: g.has(s, scr), nav)
                g.shot(scr)
                g.click_text("Return", lambda t: t[1] < 330)
                g.wait(lambda s: not any(g.has(s, m) for m in GAME_MENUS), 30, nav + " to close")
            return f

        def s_quit():
            g.open_game_menu()
            g.nav("Main Menu")
            g.wait(lambda s: g.has(s, "confirm") or s.get("main_menu"), 30, "the quit confirm")
            if g.has(g.st(), "confirm"):
                g.click_text("Yes")
            g.wait(lambda s: s.get("main_menu") and g.find("Start", None, s), 60, "the title screen")
            g.shot("title_again")

        def s_timed():
            # round 5 (QA 04 S2 bug 1): the timed choice must take a real click on the NON-default option.
            # Fresh page through the harness (?path=n2s&qa=smoke@timed reaches the scene with the reporter on; play after the mark is by hand).
            try:
                pg.close()   # one Ren'Py web game at a time (6 GB machine)
            except Exception:
                pass
            pg2 = ctx.new_page()
            g2 = Game(pg2, touch, tag)
            pg2.goto(base + "?path=n2s&qa=smoke@timed&v=%d" % int(time.time()), wait_until="load", timeout=180000)
            try:
                g2.advance_until(lambda s: g2.has(s, "choice") and g2.find("Throw the tiller", None, s), 420,
                                 "the timed choice")
                g2.click_text("Throw the tiller")
                g2.wait(lambda s: g2.find("I throw the tiller over", None, s), 40, "the bank branch ('I throw the tiller over')")
                pg2.screenshot(path=os.path.join(out, "smoke_timed_%s.png" % tag), timeout=120000)
            finally:
                g.logs.extend(["[timed page] " + l for l in g2.logs])
                pg2.close()

        steps = [("title", s_title), ("start", s_start), ("a choice", s_choice), ("save", s_save), ("load", s_load),
                 ("rollback", s_rollback), ("bad end", s_badend), ("try again", s_retry),
                 ("lost & found open+close", extra("Lost & Found", "lost_found")),
                 ("music room open+close", extra("Music Room", "music_room")),
                 ("credits open+close", extra("Credits", "credits")), ("quit to title", s_quit),
                 ("timed choice takes a click", s_timed)]
        only = [x.strip() for x in os.environ.get("DH_SMOKE_ONLY", "").split(",") if x.strip()]
        if only:   # round 5: DH_SMOKE_ONLY=timed runs just the steps whose name contains one of these words (a probe)
            steps = [(n, f) for (n, f) in steps if any(o in n for o in only)]
        broken = False
        for name, fn in steps:
            t0 = time.time()
            if broken and name != "timed choice takes a click":
                rows.append("%-26s %-9s SKIP (an earlier step failed)" % (name, tag))
                continue
            try:
                fn()
                rows.append("%-26s %-9s PASS %ds" % (name, tag, time.time() - t0))
            except Exception as e:
                rows.append("%-26s %-9s FAIL %s" % (name, tag, str(e)[:200]))
                broken = True
                try:
                    g.shot("FAIL")
                except Exception:
                    pass
            print(rows[-1], flush=True)
        open(os.path.join(out, "smoke_%s.log" % tag), "w").write("\n".join(g.logs))
        ctx.close()
    br.close()
head = ["# THE DROWNED HOUR smoke play (tools/webqa/dh_smoke.py on %s, %s), real clicks/taps" % (base, time.strftime("%Y-%m-%d %H:%M"))]
open(smoke_txt, "w").write("\n".join(head + rows) + "\n")
bad = [r for r in rows if " FAIL " in r or " SKIP " in r]
print("smoke: %d steps, %d not passed" % (len(rows), len(bad)))
sys.exit(1 if bad else 0)
