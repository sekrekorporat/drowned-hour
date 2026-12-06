#!/usr/bin/env python3
"""Procedural sound effects for THE DROWNED HOUR (own work, CC0). Writes OGG files into game/audio/sfx."""
import numpy as np, subprocess, os, sys, tempfile, wave

SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else "game/audio/sfx"
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(1203)

def t(d): return np.arange(int(SR * d)) / SR
def env(n, a, r, shape=1.0):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e
def lp(x, fc):  # one-pole low-pass
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for k in range(len(x)):
        s = (1 - a) * x[k] + a * s; y[k] = s
    return y
def lp_fast(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))
def hp_fast(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 - 1 / np.sqrt(1 + (f / max(fc, 1)) ** 4)), len(x))
def bp_fast(x, lo, hi): return hp_fast(lp_fast(x, hi), lo)
def reverb(x, rt=1.6, wet=0.3):
    n = int(SR * rt); ir = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n)
    ir = lp_fast(ir, 5000); L = len(x) + n; N = 1 << (L - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:L]
    y = y / (np.max(np.abs(y)) + 1e-9) * np.max(np.abs(x))
    out = np.zeros(len(y)); out[: len(x)] += x * (1 - wet); out += y * wet
    return out
def save(name, x, stereo_w=0.0, gain=0.9, loop=False, af=None):
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    if stereo_w:
        d = int(SR * 0.011)
        # loops: the 11 ms widening delay wraps around (round 2: a zero-filled start made a click at the seam)
        r = np.roll(x, d) if loop else np.concatenate([np.zeros(d), x])[: len(x)]
        st = np.stack([x, x * (1 - stereo_w) + r * stereo_w], 1)
    else:
        st = np.stack([x, x], 1)
    with tempfile.TemporaryDirectory() as td:
        wp = os.path.join(td, "a.wav")
        with wave.open(wp, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((st * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wp] + (["-af", af] if af else []) +
                       ["-c:a", "libvorbis", "-q:a", "5", os.path.join(OUT, name + ".ogg")], check=True)
    print("wrote", name)

def drops(d, rate, lo, hi, amp=0.25):
    n = int(SR * d); x = np.zeros(n)
    for _ in range(int(d * rate)):
        p = rng.integers(0, n - 2000); f = rng.uniform(lo, hi); L = rng.integers(300, 1400)
        tt = np.arange(L) / SR
        x[p:p + L] += amp * rng.uniform(.2, 1) * np.sin(2 * np.pi * f * tt * (1 + 2 * tt)) * np.exp(-tt * rng.uniform(60, 160))
    return x

# 1 rain on harbour (seamless 24 s loop)
d = 24.0; n = int(SR * d)
noise = rng.standard_normal(n)
rain = bp_fast(noise, 400, 7000) * 0.5 + lp_fast(rng.standard_normal(n), 300) * 0.6
rain += drops(d, 90, 1800, 5200, 0.18) + drops(d, 25, 600, 1200, 0.25)
swell = 0.85 + 0.15 * np.sin(2 * np.pi * np.arange(n) / n * 2)
lap = lp_fast(rng.standard_normal(n), 120) * (0.6 + 0.4 * np.sin(2 * np.pi * np.arange(n) / n * 5))
x = rain * swell + lap * 1.5
xf = int(SR * 1.5); x[:xf] = x[:xf] * np.linspace(0, 1, xf) + x[-xf:] * np.linspace(1, 0, xf); x = x[:-xf]
save("amb_rain_harbour", x, 0.6, 0.6)

# 2 canal water lapping (loop 16 s), for indoor/quiet scenes
d = 16.0; n = int(SR * d)
x = lp_fast(rng.standard_normal(n), 220) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * np.arange(n) / SR * 0.35)))
x += drops(d, 14, 300, 700, 0.3)
xf = int(SR * 1.0); x[:xf] = x[:xf] * np.linspace(0, 1, xf) + x[-xf:] * np.linspace(1, 0, xf); x = x[:-xf]
xf = int(SR * 0.05); x[:xf] = x[:xf] * np.linspace(0, 1, xf) + x[-xf:] * np.linspace(1, 0, xf); x = x[:-xf]   # + 50 ms seam fold
save("amb_water", x, 0.5, 0.5, loop=True)

# 3 drawer (wooden slide + knock)
d = 0.7; n = int(SR * d); tt = t(d)
slide = bp_fast(rng.standard_normal(n), 300, 2500) * env(n, 0.05, 0.25) * (tt < 0.45)
knock = np.zeros(n); k0 = int(0.45 * SR); L = int(0.2 * SR); kk = np.arange(L) / SR
knock[k0:k0 + L] = (np.sin(2 * np.pi * 140 * kk) + 0.5 * np.sin(2 * np.pi * 310 * kk)) * np.exp(-kk * 30)
save("drawer", reverb(slide * 0.5 + knock, 0.5, 0.15))

# 4 glass touch (hand on cold window: soft thump + high ring)
d = 2.5; tt = t(d)
ring = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dcy) for f, a, dcy in ((2350, .5, 3), (3710, .3, 4), (5200, .2, 6)))
thump = lp_fast(rng.standard_normal(len(tt)), 400) * np.exp(-tt * 40)
save("glass", reverb(ring * 0.4 + thump, 2.0, 0.35))

# 5 heartbeat (1.2 s loop, lub-dub)
d = 1.2; n = int(SR * d); x = np.zeros(n)
for st, a in ((0.0, 1.0), (0.24, 0.7)):
    p = int(st * SR); L = int(0.18 * SR); kk = np.arange(L) / SR
    x[p:p + L] += a * np.sin(2 * np.pi * (55 - 25 * kk) * kk) * np.exp(-kk * 22)
save("heartbeat", lp_fast(x, 200), 0, 0.95)

# 6 far harbour bell (inharmonic, long tail)
d = 7.0; tt = t(d)
bell = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dc) for f, a, dc in
           ((196, 1, .5), (392 * 1.002, .5, .8), (466, .35, 1.0), (588, .3, 1.3), (785, .2, 1.8), (1040, .12, 2.5)))
bell *= env(len(tt), 0.004, 1.5)
save("bell_far", reverb(lp_fast(bell, 2500), 3.5, 0.55), 0.5, 0.7)

# 7 splash (something heavy into the canal)
d = 2.2; n = int(SR * d); tt = t(d)
sp = bp_fast(rng.standard_normal(n), 200, 6000) * np.exp(-tt * 4) * env(n, 0.005, 0.5)
sp += lp_fast(rng.standard_normal(n), 150) * np.exp(-tt * 3) * 2
sp += drops(d, 60, 800, 3000, 0.3) * np.exp(-tt * 1.5)
save("splash", reverb(sp, 1.0, 0.25), 0.4)

# 8 footsteps on wet boards (4 steps)
d = 2.0; n = int(SR * d); x = np.zeros(n)
for k in range(4):
    p = int((0.1 + k * 0.45) * SR); L = int(0.25 * SR); kk = np.arange(L) / SR
    x[p:p + L] += (np.sin(2 * np.pi * 95 * kk) * np.exp(-kk * 35) + bp_fast(rng.standard_normal(L), 800, 4000) * np.exp(-kk * 25) * 0.4)
save("steps_boards", reverb(x, 0.8, 0.2))

# 9 impact (body hits / punch, with low boom)
d = 1.6; n = int(SR * d); tt = t(d)
imp = lp_fast(rng.standard_normal(n), 1800) * np.exp(-tt * 30) + np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 5) * 1.4
save("impact", reverb(imp, 1.2, 0.2))

# 10 metal clang (lance against iron)
d = 2.4; tt = t(d)
cl = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dc) for f, a, dc in ((523, 1, 3), (1307, .7, 4), (2190, .5, 5), (3411, .4, 7), (4870, .3, 9)))
cl += bp_fast(rng.standard_normal(len(tt)), 2000, 9000) * np.exp(-tt * 60) * 2
save("clang", reverb(cl, 1.6, 0.3), 0.5, af="alimiter=limit=0.80:attack=1:release=60:level=disabled")   # was +0.3 dBTP

# 11 whoosh (lance swing / dash)
d = 0.8; n = int(SR * d); tt = t(d)
wh = np.zeros(n); src = rng.standard_normal(n)
for k, fc in enumerate(np.geomspace(300, 3500, 8)):
    seg = slice(int(k * n / 8), int((k + 1) * n / 8))
    wh[seg] = bp_fast(src, fc * 0.7, fc * 1.4)[seg]
wh *= np.sin(np.pi * tt / d) ** 2
save("whoosh", wh, 0.7)

# 12 coin on wood (clink + spin)
d = 1.6; tt = t(d); x = np.zeros(len(tt))
for k, st in enumerate((0.0, 0.18, 0.31, 0.40, 0.46, 0.50)):
    p = int(st * SR); L = len(tt) - p; kk = np.arange(L) / SR
    x[p:] += (0.8 ** k) * (np.sin(2 * np.pi * 4100 * kk) + .6 * np.sin(2 * np.pi * 6300 * kk)) * np.exp(-kk * 25)
save("coin", reverb(x, 0.7, 0.2), 0, 0.6)

# 13 oars at night (creak + dip, x3)
d = 6.0; n = int(SR * d); x = np.zeros(n)
for k in range(3):
    p = int((0.2 + k * 1.9) * SR); L = int(0.5 * SR); kk = np.arange(L) / SR
    creak = np.sin(2 * np.pi * (180 + 90 * np.sin(2 * np.pi * 3 * kk)) * kk) * np.sign(np.sin(2 * np.pi * 37 * kk)) * env(L, 0.05, 0.2) * 0.25
    x[p:p + L] += lp_fast(creak, 1500)
    q = p + int(0.6 * SR); L2 = int(0.9 * SR); kk2 = np.arange(L2) / SR
    x[q:q + L2] += bp_fast(rng.standard_normal(L2), 250, 2500) * np.exp(-kk2 * 5) * env(L2, 0.08, 0.3) * 0.6
save("oars", reverb(x, 2.2, 0.45), 0.6, 0.6)

# 14 low boom (cut-in / reveal hit)
d = 3.0; tt = t(d)
bm = np.sin(2 * np.pi * (48 - 10 * tt) * tt) * np.exp(-tt * 1.6) + lp_fast(rng.standard_normal(len(tt)), 90) * np.exp(-tt * 2) * 2
save("boom", reverb(bm, 2.5, 0.3), 0.3)

# 15 paper rustle (newspaper / ledger)
d = 1.0; n = int(SR * d); tt = t(d)
pr = hp_fast(rng.standard_normal(n), 1500) * (np.abs(np.sin(2 * np.pi * 7 * tt)) ** 3) * env(n, 0.02, 0.3)
save("paper", pr, 0.5, 0.5)

# 16 kettle tick / small metallic ticks while cooling
d = 3.0; n = int(SR * d); x = np.zeros(n)
for st in (0.1, 0.9, 1.3, 2.2, 2.7):
    p = int(st * SR); L = int(0.06 * SR); kk = np.arange(L) / SR
    x[p:p + L] += np.sin(2 * np.pi * 2900 * kk) * np.exp(-kk * 90)
save("kettle", x, 0, 0.35)

# 17 door (latch + creak)
d = 1.5; n = int(SR * d); tt = t(d)
latch = np.zeros(n); L = int(0.08 * SR); kk = np.arange(L) / SR
latch[:L] = bp_fast(rng.standard_normal(L), 1500, 6000) * np.exp(-kk * 60)
cr = np.sin(2 * np.pi * (300 + 140 * tt) * tt) * np.sign(np.sin(2 * np.pi * 45 * tt)) * env(n, 0.2, 0.4) * 0.2 * (tt > 0.15)
save("door", reverb(latch + lp_fast(cr, 2000), 0.6, 0.2))

# 18 rope/line paying out (whirr)
d = 1.4; n = int(SR * d); tt = t(d)
rp = bp_fast(rng.standard_normal(n), 900, 3500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * (30 + 40 * tt) * tt))) * env(n, 0.05, 0.4)
save("line", rp, 0.5, 0.6)
