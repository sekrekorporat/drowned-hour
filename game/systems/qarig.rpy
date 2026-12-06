## THE DROWNED HOUR · screen rig (round 4, P1 item 8; STANDARD §13.3)
## DH_QA=rig (native: env, web: ?qa=rig) opens every screen in ONE launch:
##   title: main menu, Load, Preferences, About, Help, Lost & Found, Music Room, Credits  -> Start ->
##   in game: say screen, choice, timed choice, bad-end card, skit, claim ticket, end card,
##            History, Save, Load, Preferences, Almanac.
## For each screen it walks the last rendered frame (the render tree) and logs one line
##   "RIG <key> texts=N mincap=C overlaps=K [details]" (C = smallest source cap height, px)   then   "QA_READY rig_<key>"
## (native: also saves rig_<key>.png). tools/webqa/dh_rig.py turns those lines into iter_NN/rig.txt per viewport
## (SMALL = mincap x viewport scale < 10 px; OVERLAP = two non-empty text boxes intersecting).

init python:
    import json as _dh_json

    RIG_TITLE = ["load", "preferences", "about", "help", "lost_found", "music_room", "credits"]
    RIG_GAME = ["history", "save", "load", "preferences", "almanac"]
    RIG_TITLES = {"Load": "load", "Save": "save", "Preferences": "preferences", "About": "about", "Help": "help",
                  "Lost & Found": "lost_found", "Music Room": "music_room", "Credits": "credits",
                  "History": "history", "Almanac": "almanac"}

    def _dh_rig_text(d):
        out = []
        for t in (getattr(d, "text", None) or []):
            if isinstance(t, basestring):
                out.append(t)
        s = renpy.filter_text_tags("".join(out), allow=set()) if out else ""
        return s.strip()

    def _dh_text_boxes():
        R = renpy.display.render
        root = R.screen_render
        boxes = []
        seen = set()
        if root is not None:
            stack = [(root, 0.0, 0.0)]
            while stack:
                r, x, y = stack.pop()
                for d in (r.render_of or []):
                    if isinstance(d, renpy.text.text.Text):
                        s = _dh_rig_text(d)
                        k = (id(d), int(x), int(y))
                        if s and k not in seen and r.width > 1 and r.height > 1:
                            seen.add(k)
                            try:
                                # source cap height in px: size x the font's OS/2 cap height (Plex 0.698, Cormorant 0.625)
                                sz = float(d.style.size) * (0.698 if "Plex" in str(d.style.font) else 0.625)
                            except Exception:
                                sz = 0
                            # the Text render can be as big as the space it was given; the ink is its texture children
                            bx = []
                            for c in r.children:
                                cw, ch = getattr(c[0], "width", 0) or 0, getattr(c[0], "height", 0) or 0
                                if cw > 0 and ch > 0:
                                    bx.append((c[1], c[2], c[1] + cw, c[2] + ch))
                            if bx:
                                x0 = min(q[0] for q in bx); y0 = min(q[1] for q in bx)
                                x1 = max(q[2] for q in bx); y1 = max(q[3] for q in bx)
                                boxes.append((x + x0, y + y0, float(x1 - x0), float(y1 - y0), sz, s[:40]))
                            else:
                                boxes.append((x, y, float(r.width), float(r.height), sz, s[:40]))
                for rc in r.children:
                    if isinstance(rc[0], R.Render):
                        stack.append((rc[0], x + rc[1], y + rc[2]))
        return [b for b in boxes if b[0] < 1280 and b[1] < 720 and b[0] + b[2] > 0 and b[1] + b[3] > 0]

    def dh_rig_scan(key):
        boxes = _dh_text_boxes()
        over = []
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[5] == b[5] and abs(a[0] - b[0]) < 3 and abs(a[1] - b[1]) < 3:
                    continue   # the same text drawn twice in place (outline / shadow copy)
                ix = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
                iy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
                if ix > 3 and iy > 3:
                    over.append("%s|%s" % (a[5], b[5]))
        if os.environ.get("DH_RIG_DEBUG"):
            for b in boxes:
                dh_log("RIGBOX %s %d,%d %dx%d c%.1f %s" % (key, b[0], b[1], b[2], b[3], b[4], b[5]))
        sizes = [b[4] for b in boxes if b[4] > 0]
        small = sorted(boxes, key=lambda b: b[4])[:1]
        detail = {"min": small[0][5] if small else "", "over": over[:4]}
        dh_log("RIG %s texts=%d mincap=%.1f overlaps=%d %s" % (key, len(boxes), min(sizes) if sizes else 0,
               len(over), _dh_json.dumps(detail)))

    def dh_rig_ready(key):
        try:
            dh_rig_scan(key)
        except Exception as e:
            dh_log("RIG %s texts=0 mincap=0 overlaps=0 {\"scan_error\": %r}" % (key, str(e)[:80]))
        if not renpy.emscripten:
            try:
                renpy.screenshot(os.path.join(DH_OUT, "rig_%s.png" % key))
            except Exception:
                pass
        dh_log("QA_READY rig_" + key)

    def dh_rig_menu_key(title):
        k = RIG_TITLES.get(title, title.lower().replace(" ", "_"))
        return ("title_" if main_menu else "game_") + k

    def dh_rig_menu_next(title):
        k = RIG_TITLES.get(title, "")
        seq = RIG_TITLE if main_menu else [s for s in RIG_GAME if renpy.has_screen(s)]
        if k in seq and seq.index(k) + 1 < len(seq):
            return ShowMenu(seq[seq.index(k) + 1])
        return Start() if main_menu else Return()

    class _DhRigItem(object):
        def __init__(self, caption):
            self.caption = caption
            self.action = NullAction()
            self.chosen = False
            self.args = ()
            self.kwargs = {}

    def dh_rig_choice(captions):
        return [_DhRigItem(c) for c in captions]

screen dh_rig_tick(key):
    zorder 200
    timer 2.5 action Function(dh_rig_ready, key)

label dh_rig:
    $ dh_qa_seed()
    $ _window = True
    camera at cam_reset
    scene bg booth at bgc
    show screen clock("01:05")
    show bione at bust_left
    window show
    $ renpy.say(io, "Rig: the say box with a speaker name and two lines of text, so the wrap and the name plate show at this size.", interact=False)
    show screen dh_rig_tick("game_dialogue")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    window hide
    $ renpy.show_screen("choice", items=dh_rig_choice(["Eat the noodles.", "Skip them. There's no time.", "Let Tamsin sign for us."]))
    show screen dh_rig_tick("game_choice")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    hide screen choice
    $ dh_timed = 30.0
    $ dh_timed_default = 0
    $ renpy.show_screen("choice", items=dh_rig_choice(["Hold her straight.", "Let the current take the bow."]))
    show screen dh_rig_tick("game_timed")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    hide screen choice
    $ dh_timed = 0.0
    hide screen clock
    hide bione
    scene black
    show screen badend_card("BE08")
    show screen dh_rig_tick("game_badend")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    hide screen badend_card
    scene bg booth at bgc
    show black onlayer master as dim:
        alpha 0.45
    show bwren at bust_in_right
    window show
    $ renpy.say(w, "Ding ding! Welcome to Lost and Found, where the dead come to fill out paperwork, and the paperwork fills out you.", interact=False)
    show screen dh_rig_tick("game_skit")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    show screen claim_ticket("BE08")
    show screen dh_rig_tick("game_ticket")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    hide screen claim_ticket
    window hide
    hide bwren
    hide dim
    scene black
    show screen chapter_card("END OF NIGHT THREE", "Next: Night Four", "")
    show screen dh_rig_tick("game_endcard")
    $ renpy.pause(7.0, hard=True)
    hide screen dh_rig_tick
    hide screen chapter_card
    scene bg booth at bgc
    show screen clock("01:05")
    $ renpy.run(ShowMenu("history"))
    $ dh_log("QA_DONE rig")
    if not renpy.emscripten:
        $ os._exit(0)
    "Rig finished."
    return

## ---- smoke play (§13.2): DH_QA=smoke (web: ?qa=smoke) plays normally with REAL clicks from tools/webqa/dh_smoke.py.
## The game only reports what is on screen (which screens are up, and every text with its centre in 1280x720
## coordinates) as "DH SMOKE {...}" console lines whenever that changes, so the driver knows where to click.
init python:
    SMOKE_SCREENS = ["main_menu", "say", "choice", "save", "load", "preferences", "history", "lost_found",
                     "music_room", "credits", "almanac", "confirm", "badend_card", "claim_ticket", "game_menu", "nvl"]
    _dh_smoke_last = [None]
    def dh_smoke_tick():
        try:
            scr = [n for n in SMOKE_SCREENS if renpy.get_screen(n)]
            txt = [[b[5], int(b[0] + b[2] / 2), int(b[1] + b[3] / 2)] for b in _dh_text_boxes()]
            st = {"screens": scr, "texts": txt, "main_menu": bool(main_menu)}
            j = _dh_json.dumps(st, sort_keys=True)
            if j != _dh_smoke_last[0]:
                _dh_smoke_last[0] = j
                dh_log("SMOKE " + j)
        except Exception as e:
            dh_log("SMOKE {\"error\": %s}" % _dh_json.dumps(str(e)[:80]))
    # a periodic callback, not an overlay screen: overlays are suppressed in the main and game menus
    import time as _dh_time
    _dh_smoke_t = [0.0]
    def _dh_smoke_periodic():
        now = _dh_time.time()
        if now - _dh_smoke_t[0] >= 0.5:
            _dh_smoke_t[0] = now
            dh_smoke_tick()
    if DH_QA == "smoke" or DH_QA.startswith("smoke@"):
        config.periodic_callbacks.append(_dh_smoke_periodic)

    ## round 5: in smoke mode every mouse press/release is logged with the widget that has focus, so a lost click
    ## (QA 04 S2 bug 1) shows where it went. An overlay displayable sees each event first and passes it on.
    import pygame_sdl2 as _dh_pg
    class _DhClickLog(renpy.Displayable):
        def render(self, w, h, st, at):
            return renpy.Render(1, 1)
        def event(self, ev, x, y, st):
            if ev.type in (_dh_pg.MOUSEBUTTONDOWN, _dh_pg.MOUSEBUTTONUP):
                f = renpy.display.focus.get_focused()
                cap = ""
                try:
                    cap = "".join(str(s) for s in getattr(getattr(f, "child", None), "text", []))[:32]
                except Exception:
                    pass
                dh_log("SMOKE_CLICK %s %d,%d t=%.2f focus=%s %r" % ("down" if ev.type == _dh_pg.MOUSEBUTTONDOWN else "up",
                       x, y, _dh_time.time(), type(f).__name__ if f is not None else None, cap))
            return None
    def _dh_click_overlay():
        ui.add(_DhClickLog())
    if DH_QA == "smoke" or DH_QA.startswith("smoke@"):
        config.overlay_functions.append(_dh_click_overlay)
