## THE DROWNED HOUR · systems (M1)
## Variables, characters, audio channels, ATL kit, QA/autoplay harness, endings and Lost & Found bookkeeping.

init -20 python:
    import os
    DH_AUTOPLAY = os.environ.get("DH_AUTOPLAY", "")
    DH_QA = os.environ.get("DH_QA", "")
    DH_OUT = os.environ.get("DH_OUT", "/tmp/dh_out")
    if renpy.emscripten:
        try:
            import emscripten
            _q = emscripten.run_script_string("window.location.search") or ""
            for _kv in _q.lstrip("?").split("&"):
                if _kv.startswith("qa="):
                    DH_QA = _kv[3:]
                elif _kv.startswith("path="):
                    DH_AUTOPLAY = _kv[5:]
        except Exception:
            pass

    # Autoplay paths: menu key -> index of the choice to take (0 when a key is missing).
    AUTOPATHS = {
        "main_ione":   {"ch1_after": 0},
        "main_tamsin": {"ch1_after": 1, "ch1_noodles": 1},
        "be01": {"pro_hold": 1},
        "be02": {"ch1_coin": 1},
        "be03": {"ch1_hook": 1},
        "be04": {"ch1_voice": 1},
        "pro_booth":   {"pro_step": 1},
        "ch1_nothungry": {"ch1_noodles": 2},
        # Night 2 (round 3). n2_main plays from Start to the Night 2 end card; the others start at Night 2 with the
        # stats a Night 1 path would leave (AUTOSTART), so each stays well under a minute.
        "n2_main":   {},
        "n2s":       {},
        "n2_tamsin": {"ch2_tell": 1},
        "n2_ask":    {"ch2_morning": 1, "ch2_baker": 1, "ch2_bite": 1, "ch2_timed": 1},
        "be05": {"ch2_oars": 1, "ch2_follow": 1},
        "be06": {"ch2_punch": 1},
        "be07": {"ch2_tell": 1},
        "n2_timeout": {"ch2_timed": "timeout"},
        # Night 3 (round 4). n3_main plays from the start of Night 2 through the N2 card into Night 3 (THROUGH_N2);
        # the others start at Night 3 with the stats a Night 2 path would leave.
        "n3_main":     {},
        "n3s":         {},
        "n3_low_bond": {},
        "n3_tamsin":   {"ch3_rsvp": 1, "ch3_guest": 2, "ch3_pell": 2},
        "n3_tower":    {"ch3_noodles": 1, "ch3_pell": 3, "ch3_stepin": 1, "ch3_split": 1},
        "be08": {"ch3_stepin": 1, "ch3_current": 1, "ch3_current2": 1},
        "be09": {"ch3_pell": 1},
        "be10": {"ch3_noodles": 1, "ch3_noodles2": 1},
        "be11": {"ch3_guest": 1},
        # Night 4 (round 5). All start at ch4_start with the stats a Night 3 Route A path would leave (_N3_*).
        "n4s":        {},
        "n4_bites":   {"ch4_price": 1, "ch4_row": 1, "ch4_fog": 2},
        "be12":       {"ch4_price": 1, "ch4_row": 2, "ch4_be12": 1},
        "be14":       {"ch4_row": 0, "ch4_fog": 1},
        "n4_coin":    {"ch4_price": 2},
        "n4_timeout": {"ch4_fog": "timeout"},
    }
    # Night 1 stats a path would carry into Night 2 (main_ione: tamsin_bond 1, ione_trust 1; main_tamsin: bond 2).
    _N1_IONE = {"tamsin_bond": 1, "ione_trust": 1, "has_hook": True, "drowned": 1, "forecast": 2, "ch1_choice": "ione"}
    _N1_TAMSIN = {"tamsin_bond": 2, "ione_trust": 0, "has_hook": True, "drowned": 1, "forecast": 2, "ch1_choice": "tamsin"}
    # Night 2 stats a path would carry into Night 3 (n2s: trust 3, bond 2, drowned 2 after the baker's step-in).
    _N2_IONE = {"tamsin_bond": 2, "ione_trust": 3, "has_hook": True, "drowned": 2, "forecast": 2, "settled": 1,
                "ch1_choice": "ione"}
    _N2_TAMSIN = {"tamsin_bond": 3, "ione_trust": 1, "has_hook": True, "drowned": 2, "forecast": 2, "settled": 1,
                  "ch1_choice": "tamsin"}
    _N2_LOW = {"tamsin_bond": 1, "ione_trust": 1, "has_hook": True, "drowned": 2, "forecast": 2, "settled": 1,
               "ch1_choice": "ione"}
    # Night 3 Route A stats carried into Night 4 (spec 05: _N3_IONE trust 4 bond 3 drowned 2 hunger 3; _N3_LOW 1/1/3/4).
    _N3_IONE = dict(_N2_IONE, ione_trust=4, tamsin_bond=3, drowned=2, hunger=3)
    _N3_LOW = dict(_N2_LOW, ione_trust=1, tamsin_bond=1, drowned=3, hunger=4)
    AUTOSTART = {"n2s": ("ch2", _N1_IONE), "n2_tamsin": ("ch2", _N1_TAMSIN), "n2_ask": ("ch2", _N1_TAMSIN),
                 "be05": ("ch2", _N1_IONE), "be06": ("ch2", _N1_IONE), "be07": ("ch2", _N1_IONE),
                 "n2_timeout": ("ch2", _N1_IONE), "n3_main": ("ch2", _N1_IONE),
                 "n3s": ("ch3", _N2_IONE), "n3_low_bond": ("ch3", _N2_LOW), "n3_tamsin": ("ch3", _N2_TAMSIN),
                 "n3_tower": ("ch3", _N2_IONE), "be08": ("ch3", _N2_IONE), "be09": ("ch3", _N2_IONE),
                 "be10": ("ch3", dict(_N2_IONE, noodles_skipped=1)), "be11": ("ch3", _N2_IONE),
                 "n4s": ("ch4_start", _N3_IONE), "n4_bites": ("ch4_start", _N3_IONE), "be12": ("ch4_start", _N3_LOW),
                 "be14": ("ch4_start", _N3_IONE), "n4_coin": ("ch4_start", dict(_N3_IONE, took_warm_coin=True)),
                 "n4_timeout": ("ch4_start", _N3_IONE)}
    # Paths that play on past the Night 2 card into Night 3 (every other Night 2 path stops there).
    THROUGH_N2 = set(["n3_main"])
    # Paths that play on past the Night 1 milestone (every other path stops there, as in M1).
    PAST_M1 = set(["n2_main"]) | set(AUTOSTART)
    DH_START = os.environ.get("DH_START", "")

    def dh_milestone(mid):
        """A milestone (end of a night) is logged like an ending; autoplay paths that end there stop."""
        persistent.endings = (persistent.endings or set()) | {mid}
        dh_log("ENDING %s %s" % (DH_AUTOPLAY or "-", mid))
        if DH_AUTOPLAY and not DH_QA and DH_AUTOPLAY not in PAST_M1:
            renpy.quit()

    def dh_log(msg):
        try:
            if renpy.emscripten:
                import emscripten
                emscripten.run_script("console.log(%r)" % ("DH " + msg))
            else:
                if not os.path.isdir(DH_OUT):
                    os.makedirs(DH_OUT)
                with open(os.path.join(DH_OUT, "autoplay.log"), "a") as f:
                    f.write(msg + "\n")
        except Exception:
            pass

    ## Round 4 (QA 03 S2): "Try again" after a bad end brought the clock and picture back but not the sound.
    ## Every menu (except the bad end's own) keeps what the music / amb / echo channels and the 3 fight stems were
    ## playing (file, relative volume, channel volume); badend's retry plays it back (dh_audio_restore) and the
    ## autoplay harness compares the two (dh_retry_check, one RETRY line per bad end in check.sh).
    DH_AUDIO_CHANNELS = ("music", "amb", "echo", "stem_perc", "stem_str", "stem_lead")
    def dh_audio_snap():
        snap = {}
        for ch in DH_AUDIO_CHANNELS:
            try:
                ctx = renpy.audio.audio.get_channel(ch).context
                snap[ch] = (tuple(ctx.last_filenames or ()), float(ctx.last_relative_volume), float(ctx.secondary_volume))
            except Exception:
                snap[ch] = ((), 1.0, 1.0)
        return snap
    def dh_audio_restore(snap, fadein=1.0):
        if not snap:
            return
        stems = [ch for ch in DH_AUDIO_CHANNELS if ch.startswith("stem_") and snap.get(ch, ((),))[0]]
        for ch in DH_AUDIO_CHANNELS:
            files, rv, sv = snap.get(ch, ((), 1.0, 1.0))
            if not files:
                renpy.music.stop(channel=ch, fadeout=0.5)
                continue
            renpy.music.set_volume(sv, 0, channel=ch)
            renpy.music.play(list(files), channel=ch, fadein=(0 if ch in stems else fadein),
                             relative_volume=rv, synchro_start=(ch in stems))
    def dh_retry_check(eid):
        now = dh_audio_snap()
        bad = []
        for ch in DH_AUDIO_CHANNELS:
            a = store.dh_last_audio.get(ch, ((), 1.0, 1.0)) if store.dh_last_audio else ((), 1.0, 1.0)
            b = now.get(ch)
            if tuple(a[0]) != tuple(b[0]) or (a[0] and abs(a[2] - b[2]) > 0.01):
                bad.append("%s:%s/%.2f!=%s/%.2f" % (ch, ",".join(a[0]) or "-", a[2], ",".join(b[0]) or "-", b[2]))
        playing = " ".join("%s=%s@%.2f" % (ch, (",".join(now[ch][0]).split("/")[-1] or "-"), now[ch][2]) for ch in DH_AUDIO_CHANNELS if now[ch][0])
        dh_log("RETRY %s %s (%s) clock %s" % (eid, "OK" if not bad else "MISMATCH " + " ".join(bad), playing or "silence", store.dh_menu_clock or "-"))
        if DH_AUTOPLAY and not DH_QA:
            renpy.quit()

    def dh_timeout_check():
        """n2_timeout: the countdown ran out at ch2_timed; it must not have paid the bank option's ione_trust."""
        if DH_AUTOPLAY == "n2_timeout":
            ok = store.ione_trust == store.dh_trust_before_timed
            dh_log("TIMEOUT_CHECK %s ione_trust %d -> %d" % ("ok" if ok else "FAIL", store.dh_trust_before_timed, store.ione_trust))

    import time as _dh_qtime
    def dh_menu(items, **kwargs):
        if store.menu_key != "be_after":
            store.dh_last_audio = dh_audio_snap()
            store.dh_menu_clock = store.dh_last_clock   # the time on the HUD at the last real choice (for Try again)
            if store.dh_timed:
                store.dh_trust_before_timed = store.ione_trust
        if DH_AUTOPLAY and not (DH_QA and not store.dh_autoskip):
            path = AUTOPATHS.get(DH_AUTOPLAY, {})
            choices = [(l, v) for (l, v) in items if v is not None]
            idx = path.get(store.menu_key, 0)
            if idx == "timeout":
                # Round 4: the timed choice's countdown runs out (the screen takes items[dh_timed_default]).
                idx = store.dh_timed_default
                dh_log("menu %s -> TIMEOUT (default %d)" % (store.menu_key, idx))
            idx = min(idx, len(choices) - 1)
            dh_log("menu %s -> %s" % (store.menu_key, choices[idx][0]))
            v = choices[idx][1]
            store.dh_timed = 0.0
            store.dh_timed_default = 0
            store.dh_timed_label = ""
            store.dh_choice_y = 0
            return getattr(v, "value", v)
        _old_window = store._window
        store._window = False
        try:
            _t0 = _dh_qtime.time()
            rv = renpy.display_menu(items, **kwargs)
            if DH_QA.startswith("smoke"):
                dh_log("SMOKE_MENU %s -> %r after %.2fs (t=%.2f)" % (store.menu_key, rv, _dh_qtime.time() - _t0, _dh_qtime.time()))
            return rv
        finally:
            store._window = _old_window
            store.dh_timed = 0.0
            store.dh_timed_default = 0
            store.dh_timed_label = ""
            store.dh_choice_y = 0

    def qa_take(name):
        dh_log("QA_READY " + name)
        if not renpy.emscripten:
            renpy.screenshot(os.path.join(DH_OUT, name + ".png"))
            os._exit(0)  # renpy.quit() sometimes hung at the end card; QA needs no save on exit

    def qa_mark(name):
        if DH_QA.startswith("smoke@") and DH_QA[6:] == name:
            # round 5: ?qa=smoke@<mark> = the harness reaches <mark>, then play is by hand with the smoke reporter on
            # (tools/webqa/dh_smoke.py "timed choice takes a click"); no snapshot, nothing quits
            store.dh_autoskip = False
            renpy.config.skipping = None
            dh_log("QA_READY " + name)
        elif DH_QA and DH_QA == name:
            store.dh_autoskip = False
            renpy.config.skipping = None
            renpy.show_screen("qa_snap", name=name)
        elif DH_QA.startswith("strip:") and name.startswith(DH_QA[6:] + "_"):
            # round 4: DH_QA=strip:<seq> saves <seq>_1..<seq>_5.png in one launch (5-frame strips of a sequence)
            store.dh_autoskip = False
            renpy.config.skipping = None
            renpy.show_screen("qa_strip", name=name)

    def qa_strip_take(name):
        dh_log("QA_STRIP " + name)
        if not renpy.emscripten:
            renpy.screenshot(os.path.join(DH_OUT, name + ".png"))
            if name.endswith("_5"):
                os._exit(0)
        store.dh_autoskip = True
        renpy.config.skipping = "fast"
        renpy.restart_interaction()

    def dh_ending(eid):
        persistent.endings = (persistent.endings or set()) | {eid}
        dh_log("ENDING %s %s" % (DH_AUTOPLAY or "-", eid))
        if DH_AUTOPLAY and not DH_QA and not (eid.startswith("BE") and store.retry_label) \
                and not (eid == "N2" and DH_AUTOPLAY in THROUGH_N2):
            renpy.quit()  # bad ends with a retry go on: autoplay takes "Try again" and dh_retry_check() quits

    def _dh_exc(short, full, traceback_fn):
        dh_log("EXCEPTION " + (short.strip().splitlines() or ["?"])[-1])
        os._exit(3)
    if DH_AUTOPLAY or DH_QA:
        config.exception_handler = _dh_exc

    # QA marks that open a title-menu screen (they crashed unseen in round 1: every one is now in check.sh).
    MENU_MARKS = {"lostfound": "lost_found", "musicroom": "music_room", "credits": "credits", "almanac": "almanac"}

    def dh_qa_seed():
        # the QA persistent has 2 endings + 1 claim ticket, so the lists are not empty
        persistent.endings = (persistent.endings or set()) | {"BE01", "BE03", "M1"}
        persistent.tickets = (persistent.tickets or set()) | {"BE01", "BE03"}

    # Round 3: DH_QA=menus opens every game-menu screen in one launch, in game (so History and Save exist too).
    # Native: one shot per screen (menu_<key>.png); web: one console line "DH QA_READY menu_<key>" per screen.
    MENU_SEQ = [("History", "history"), ("Save", "save"), ("Load", "load"), ("Preferences", "preferences"),
                ("Lost & Found", "lost_found"), ("Music Room", "music_room"), ("Credits", "credits"),
                ("Almanac", "almanac")]
    def _dh_menu_key(title):
        for (t, scr) in MENU_SEQ:
            if t == title:
                return scr
        return title.lower().replace(" ", "_").replace("&", "and")
    def qa_menu_next(title):
        keys = [scr for (t, scr) in MENU_SEQ if renpy.has_screen(scr)]
        k = _dh_menu_key(title)
        if k in keys and keys.index(k) + 1 < len(keys):
            return keys[keys.index(k) + 1]
        return None
    def qa_menu_ready(title):
        k = _dh_menu_key(title)
        if k == "music_room":
            mr_fight()   # play track 4 (3 stems); leaving the screen must silence them
        if not renpy.emscripten:
            try:
                renpy.screenshot(os.path.join(DH_OUT, "menu_%s.png" % k))
            except Exception:
                pass
        dh_log("QA_READY menu_" + k)
    def qa_menus_done():
        st = ",".join("%s=%s" % (c, renpy.music.get_playing(channel="stem_" + c) or "-") for c in ("perc", "str", "lead"))
        dh_log("QA_STEMS after music room: " + st)
        dh_log("QA_DONE menus")
        if not renpy.emscripten:
            os._exit(0)
        return True

    # No empty say window under a choice menu (round 1 showed an empty text box under every choice).
    config.choice_empty_window = None

define menu = dh_menu
default menu_key = ""
default dh_last_audio = {}
default dh_trust_before_timed = -1
default dh_timed_label = ""
default dh_autoskip = False

screen qa_menus_go():
    timer 5.0 action ShowMenu("history")

screen qa_strip(name):
    timer 2.2 action [Hide("qa_strip"), Function(qa_strip_take, name)]

screen qa_snap(name):
    timer 3.5 action Function(qa_take, name)

init python:
    def _dh_keep_skipping():
        if store.dh_autoskip and DH_AUTOPLAY:
            renpy.config.skipping = "fast" if DH_QA else "slow"
    config.interact_callbacks.append(_dh_keep_skipping)

## ---------------- story state ----------------
default ione_trust = 0
default tamsin_bond = 0
default wren_lucid = 0
default pell_favor = 0
default drowned = 0
default forecast = 0
default hunger = 2
default settled = 0
default noodles_skipped = 0
default has_hook = False
default took_warm_coin = False
default ch1_choice = ""
default clues = set()
default retry_label = None
default persistent.endings = set()
default persistent.tickets = set()

init python:
    def clue(cid):
        store.clues.add(cid)

## ---------------- characters ----------------
define narrator = Character(None, what_color="#efe6d2")
define nv = Character(None, kind=nvl, what_color="#efe6d2", what_size=30)
define io = Character("IONE", who_color="#1a1406", what_color="#f3e2c2")
define t = Character("TAMSIN", who_color="#1a1406", what_color="#e4f0e4")
define p = Character("HARBOURMASTER PELL", who_color="#1a1406")
define cr = Character("CRANE", who_color="#1a1406", what_color="#c9d0d2", what_italic=True)
define ab = Character("ABENA", who_color="#1a1406")
define li = Character("LINUS", who_color="#1a1406")
define ru = Character("RUTH CALLOWAY", who_color="#1a1406")
define pim = Character("PIM", who_color="#1a1406")
define w = Character("WREN", who_color="#1a1406", what_color="#dff0ff")
define cou = Character("COURIER", who_color="#1a1406", what_color="#cfe7ee", what_italic=True)
define sor = Character("SORIN", who_color="#1a1406")
define tw = Character("TIDEWARDEN", who_color="#1a1406")
define vo = Character("???", who_color="#1a1406", what_color="#bfe0d8", what_italic=True)
define e = Character("THE ECHO", who_color="#1a1406", what_color="#cfe7ee", what_italic=True)

## ---------------- audio ----------------
init python:
    renpy.music.register_channel("amb", "ambience", loop=True)
    renpy.music.register_channel("echo", "music", loop=True)
    renpy.music.register_channel("stem_perc", "music", loop=True, tight=True)
    renpy.music.register_channel("stem_str", "music", loop=True, tight=True)
    renpy.music.register_channel("stem_lead", "music", loop=True, tight=True)
    renpy.music.register_channel("sting", "sfx", loop=False)

    def fight_start():
        for ch, f in (("stem_perc", "audio/music/pier_fight_perc.ogg"), ("stem_str", "audio/music/pier_fight_str.ogg"), ("stem_lead", "audio/music/pier_fight_lead.ogg")):
            renpy.music.set_volume(0.0, 0, channel=ch)
            renpy.music.play(f, channel=ch, synchro_start=True)
    def stem(ch, vol, t=1.0):
        renpy.music.set_volume(vol, t, channel="stem_" + ch)
    def fight_stop(t=2.0):
        for ch in ("stem_perc", "stem_str", "stem_lead"):
            renpy.music.stop(channel=ch, fadeout=t)

## ---------------- images ----------------
image bg booth = "images/bg/booth_wide.jpg"
image bg canal_night = "images/bg/canal_night_wide.jpg"
image bg harbour_night = "images/bg/harbour_night_wide.jpg"
image bg pier_blue = "images/bg/pier_blue_wide.jpg"
image bg pier_nine = "images/bg/pier_nine_wide.jpg"
image bg gantry = "images/bg/gantry_wide.jpg"
image bg office = "images/bg/office_wide.jpg"
image bg street_rain = "images/bg/street_rain_wide.jpg"
image bg barge_morning = "images/bg/barge_morning_wide.jpg"
image bg quay_day = "images/bg/quay_day_wide.jpg"
image bg high_water = "images/bg/high_water_wide.jpg"
image black = Solid("#000")
image white = Solid("#fff")
image redwash = Solid("#5a0a0a")
image deepwater = Solid("#04141a")

image rain_far:
    "images/fx/rain_far.png"
    yoffset -720
    linear 0.55 yoffset 0
    repeat
image rain_near:
    "images/fx/rain_near.png"
    alpha 0.8
    yoffset -720
    linear 0.32 yoffset 0
    repeat
image rain_glass = "images/fx/rain_glass.png"
image speedlines:
    "images/fx/speedlines.png"
    alpha 0.0
    linear 0.05 alpha 0.9
    block:
        xoffset 0
        linear 0.06 xoffset 40
        linear 0.06 xoffset -10
        repeat
image vignette = "images/fx/vignette.png"

## ---------------- ATL kit (camera, shakes, flashes, cut-ins) ----------------
## Backgrounds are 1440x810, shown centred so the camera can push and pan without edges.
## Depth (round 2). Backgrounds (1440 wide) drift 96 px in 30 s = 3.2 px/s; foreground props
## (2560 wide) move 192 px in 30 s = 6.4 px/s, i.e. 2.0x the background, the same way.
transform bgc:
    subpixel True xalign 0.2 yalign 0.5
    block:
        easein_quad 30.0 xalign 0.8
        easein_quad 30.0 xalign 0.2
        repeat
transform bg_still:
    xalign 0.5 yalign 0.5
transform desat_bg:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(0.03)
transform fgpan(y=1.0):
    subpixel True xalign 0.425 yalign y
    block:
        easein_quad 30.0 xalign 0.575
        easein_quad 30.0 xalign 0.425
        repeat
## far lamps on the water: 1280 px of travel range, 0.04 in 30 s = 51 px / 30 s = 1.7 px/s (half the bg)
transform lampsdrift:
    subpixel True xalign 0.48 yalign 0.5
    block:
        easein_quad 30.0 xalign 0.52
        easein_quad 30.0 xalign 0.48
        repeat
## water surface: 0.12 of 1280 in 30 s = 5.1 px/s (1.6x the bg)
transform waterdrift(y=470):
    subpixel True xalign 0.44 yanchor 0.0 ypos y
    block:
        easein_quad 30.0 xalign 0.56
        easein_quad 30.0 xalign 0.44
        repeat
transform glow_at(x=0.5, y=0.3, z=1.0):
    xanchor 0.5 yanchor 0.5 xpos x ypos y zoom z blend "add" alpha 0.9
    block:
        linear 1.7 alpha 0.7
        linear 2.3 alpha 0.95
        repeat
transform punt_bob(x=0.40, y=505):
    subpixel True rotate_pad False xanchor 0.5 yanchor 1.0 xpos x ypos y
    block:
        easein_quad 1.6 yoffset -5 rotate 0.6
        easein_quad 1.8 yoffset 3 rotate -0.5
        repeat
transform reflect_bob(x=0.40, y=505):
    subpixel True xanchor 0.5 yanchor 0.0 xpos x ypos y alpha 0.9
    block:
        easein_quad 1.6 yoffset 4 alpha 0.7
        easein_quad 1.8 yoffset -2 alpha 0.95
        repeat
transform fc_drift(x0=0.0, x1=-24.0, t=14.0):
    subpixel True xpos 0 ypos 0 xoffset x0
    linear t xoffset x1
transform cam_slowpush(z0=1.0, z1=1.1, t=12.0):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 rotate None matrixcolor None
    zoom z0 xoffset 0 yoffset 0
    ease t zoom z1
transform cam_pulse(z=1.05):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 rotate None matrixcolor None xoffset 0 yoffset 0
    zoom 1.0
    easeout 0.07 zoom z
    easein 0.4 zoom 1.0
image fg_lamp = "images/fg/fg_lamp_rail.png"
image fg_bollards = "images/fg/fg_bollards.png"
image fg_gantry = "images/fg/fg_gantry_iron.png"
image fg_window = "images/fg/fg_booth_window.png"
image lamp_glow = "images/fx/lamp_glow.png"
image ferry_lamps = "images/fx/ferry_lamps.png"
image water_line = "images/fx/water_line.png"
image sp1_punt = Transform("images/fx/sp1_punt.png", zoom=0.42)
image sp1_reflect = Transform("images/fx/sp1_reflect.png", zoom=0.42)
image forecast_comp = "images/fx/forecast_comp.png"
image forecast_far = "images/fx/forecast_far.png"
image spray_burst = SnowBlossom("images/fx/spray.png", count=60, border=40, xspeed=(-260, 260), yspeed=(-520, -220), start=0, fast=True, horizontal=False)

transform cam_reset:
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.0 xoffset 0 yoffset 0 rotate None matrixcolor None
transform cam_push(z=1.08, t=8.0):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 rotate None matrixcolor None
    ease t zoom z xoffset 0 yoffset 0
transform cam_pull(z0=1.15, t=4.0):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom z0 xoffset 0 yoffset 0 rotate None matrixcolor None
    easeout t zoom 1.0
transform cam_whip(x0=-700, t=0.35):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.5 xoffset max(-420, min(420, x0)) yoffset 0 rotate None matrixcolor None
    easeout t xoffset 0 zoom 1.05
transform cam_tilt_up(y0=260, t=2.6):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.5 yoffset max(-240, min(240, y0)) xoffset 0 rotate None matrixcolor None
    ease t yoffset 0 zoom 1.08
transform cam_run:
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.06 xoffset 0 yoffset 0 rotate None matrixcolor None
    block:
        ease 0.18 yoffset -8 xoffset 4
        ease 0.18 yoffset 6 xoffset -5
        repeat
transform cam_drown:
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5
    parallel:
        ease 3.0 zoom 1.12 rotate 2
    parallel:
        linear 3.0 matrixcolor TintMatrix("#5f8f9a") * SaturationMatrix(0.3)
transform cam_desat:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(-0.05)
transform cam_red:
    matrixcolor TintMatrix("#e07060") * SaturationMatrix(0.4)

transform shake_small:
    xoffset 0 yoffset 0
    block:
        linear 0.04 xoffset -5 yoffset 3
        linear 0.04 xoffset 4 yoffset -3
        linear 0.04 xoffset -3 yoffset 2
        linear 0.04 xoffset 0 yoffset 0
        repeat 2
transform shake_big:
    xoffset 0 yoffset 0
    linear 0.03 xoffset -18 yoffset 9
    linear 0.03 xoffset 16 yoffset -11
    linear 0.03 xoffset -12 yoffset 7
    linear 0.03 xoffset 10 yoffset -5
    linear 0.04 xoffset -5 yoffset 3
    linear 0.05 xoffset 0 yoffset 0

define flash = Fade(0.04, 0.0, 0.35, color="#ffffff")
define flash_long = Fade(0.05, 0.12, 0.9, color="#ffffff")
define redflash = Fade(0.04, 0.0, 0.5, color="#7a1010")
define hardcut = None
define slowfade = Fade(1.0, 0.6, 1.4)
define drift = Dissolve(1.2)

## Sprites: lamplit paper-cut figures drawn in code (tools/art/make_fig.py).
## One shared zoom keeps the cast in scale: an adult stands ~86% of the 720 frame,
## head clear of the top, feet under the textbox. Pim (a child) gets a little extra.
define SPZ = 0.66
image ione = Transform("images/sprites/ione.png", zoom=SPZ)
image ione guard = Transform("images/sprites/ione_guard.png", zoom=SPZ)
image ione lunge = Transform("images/sprites/ione_lunge.png", zoom=SPZ)
image tamsin = Transform("images/sprites/tamsin.png", zoom=SPZ)
image tamsin lean = Transform("images/sprites/tamsin_lean.png", zoom=SPZ)
image tamsin arms = Transform("images/sprites/tamsin_arms.png", zoom=SPZ)
image pell = Transform("images/sprites/pell.png", zoom=SPZ)
image pell point = Transform("images/sprites/pell_point.png", zoom=SPZ)
image crane = Transform("images/sprites/crane.png", zoom=SPZ)
image crane offer = Transform("images/sprites/crane_offer.png", zoom=SPZ)
image crane tip = Transform("images/sprites/crane_tip.png", zoom=SPZ)
image pim = Transform("images/sprites/pim.png", zoom=0.78)
image pim point = Transform("images/sprites/pim_point.png", zoom=0.78)
image abena = Transform("images/sprites/abena.png", zoom=SPZ)
image abena ladle = Transform("images/sprites/abena_ladle.png", zoom=SPZ)
image wren = Transform("images/sprites/wren.png", zoom=SPZ)
image wren delight = Transform("images/sprites/wren_delight.png", zoom=SPZ)
image wren deadpan = Transform("images/sprites/wren.png", zoom=SPZ)
image linus = Transform("images/sprites/linus.png", zoom=SPZ)
image linus lean = Transform("images/sprites/linus_lean.png", zoom=SPZ)
image ruth = Transform("images/sprites/ruth.png", zoom=SPZ)
image ruth write = Transform("images/sprites/ruth_write.png", zoom=SPZ)
image courier = Transform("images/sprites/courier.png", zoom=SPZ)
image courier fall = Transform("images/sprites/courier_fall.png", zoom=SPZ)
image cabman = Transform("images/sprites/cabman.png", zoom=SPZ)
image constable = Transform("images/sprites/constable.png", zoom=SPZ)
image sorin_lying = Transform("images/sprites/sorin_lying.png", zoom=SPZ)
image forecast_body = "images/fx/forecast_comp.png"

transform sp_left:
    xalign 0.18 yalign 1.0
transform sp_right:
    xalign 0.82 yalign 1.0
transform sp_center:
    xalign 0.5 yalign 1.0
transform sp_far(x=0.7):
    xalign x yalign 0.92 zoom 0.55
transform drop_in:
    xalign 0.62 yalign 1.0 yoffset -760
    easein 0.22 yoffset 0
transform ghost:
    alpha 0.0
    linear 0.6 alpha 0.55
    block:
        linear 1.6 xoffset 6 alpha 0.45
        linear 1.6 xoffset -6 alpha 0.6
        repeat
transform fade_out_sp:
    linear 0.5 alpha 0.0

## Cut-ins: a strip slides across the frame (cinematic close-up)
transform cutin(y=0.42, side=1):
    xalign 0.5 yalign y
    xoffset (1400 * side) alpha 1.0
    easeout 0.16 xoffset 0
    pause 1.1
    easein 0.18 xoffset (-1400 * side)
transform cutin_hold(y=0.42):
    xalign 0.5 yalign y xoffset 1400
    easeout 0.16 xoffset 0
image cut_eyes = "images/cutins/ione_eyes.png"
image cut_hand = "images/cutins/hand_glass.png"
image cut_wrist = "images/cutins/wrist.png"
image cut_barb = "images/cutins/lance_barb.png"
image cut_hands = "images/cutins/crane_hands.png"
image cut_watch = "images/cutins/watch_0311.png"
image cut_coin = "images/cutins/warm_coin.png"
image split_line = "images/fx/split_line.png"

## Title card in the frame (used at chapter openings)
screen chapter_card(num, title, sub=""):
    zorder 50
    frame:
        background None
        xalign 0.5 yalign 0.45
        vbox:
            spacing 6
            text num font "fonts/IBMPlexSansCondensed-SemiBold.ttf" size dh_tsz(24) color "#d9b26a" xalign 0.5 kerning 6
            text title font "fonts/CormorantGaramond-SemiBold.ttf" size 64 color "#f3ead6" xalign 0.5
            if sub:
                text sub font "fonts/CormorantGaramond-Italic.ttf" size dh_tsz(26) color "#b8c7c6" xalign 0.5

default dh_last_clock = ""
default dh_menu_clock = ""
screen clock(tm):
    zorder 40
    ## iter 04 fix: "show screen clock(...)" over a clock already showing is a "replace", not a "show"; without the
    ## replace handler dh_last_clock kept the scene's first time and "Try again" put 02:40 up at a 02:51 choice
    on "show" action SetVariable("dh_last_clock", tm)
    on "replace" action SetVariable("dh_last_clock", tm)
    ## Round 4: top-right corner, 16 px margins (it used to sit on the booth board's "PIER NINE" header).
    text tm font "fonts/IBMPlexMono-Regular.ttf" size (28 if renpy.variant("small") else 26) color "#e8c27a" xpos 1.0 xanchor 1.0 xoffset -16 ypos 16 outlines [(2, "#0008", 0, 0)]

init 999 python:
    # QA/autoplay: always open a 1280x720 window (a smaller desktop in an earlier run gets remembered otherwise).
    if (DH_QA or DH_AUTOPLAY) and not renpy.emscripten:
        _preferences.physical_size = (config.screen_width, config.screen_height)
        _preferences.fullscreen = False
