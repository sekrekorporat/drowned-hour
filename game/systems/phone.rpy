## THE DROWNED HOUR · phone layout switch (round 2, MUST 3).
## Ren'Py web only adds the "small"/"touch" variants for a mobile user-agent string. Touch browsers that do not send
## one (and Playwright's touch emulation) got the desktop layout: quick menu ~3 px tall on a 390 px screen.
## Here any touch screen whose short side is under 768 CSS px gets the phone layout (gui.rpy small(): 30 px dialogue,
## 24 px quick menu, 34 px names). Portrait phones get a full-screen "turn sideways" card from tools/web/rotate_hint.html.

init -999 python:
    if renpy.emscripten:
        try:
            import emscripten
            _dh_touch = emscripten.run_script_int("(('ontouchstart' in window) || (navigator.maxTouchPoints > 0)) ? 1 : 0")
            _dh_short = emscripten.run_script_int("Math.min(screen.width, screen.height, window.innerWidth, window.innerHeight)")
            if _dh_touch and _dh_short < 768:
                for _v in ("touch", "mobile", "phone", "small"):
                    if _v not in config.variants:
                        config.variants.insert(0, _v)
                for _v in ("large",):
                    if _v in config.variants:
                        config.variants.remove(_v)
        except Exception:
            pass
