# SOUND 04 audition clips: offline mixes of the shipped files at the volumes the script uses (old vs new).
# Not an in-engine capture (heavy queue busy). Usage: python3 audition.py
import subprocess, numpy as np, os
SR = 44100
NEW = "/work/vn-wt/meval04/game/audio/"
OLD = "/tmp/meval04_old/"  # files from 4030a9e (round 3)
OUT = "/work/vn/loop/iter_04/audition/"
os.makedirs(OUT, exist_ok=True); os.makedirs(OLD, exist_ok=True)
subprocess.run(f"cd /work/vn && git show 4030a9e:game/audio/sfx/whoosh.ogg > {OLD}whoosh.ogg", shell=True, check=True)
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def loop_to(a, n):
    reps = int(np.ceil(n / len(a))); return np.tile(a, (reps, 1))[:n]
def fade(a, fin=0.0, fout=0.0):
    a = a.copy()
    if fin: k = int(fin * SR); k = min(k, len(a)); a[:k] *= np.linspace(0, 1, k)[:, None]
    if fout: k = int(fout * SR); k = min(k, len(a)); a[-k:] *= np.linspace(1, 0, k)[:, None]
    return a
class Mix:
    def __init__(s, dur): s.buf = np.zeros((int(dur * SR), 2), np.float32)
    def bed(s, f, vol, start=0.0, end=None, fin=0.0, fout=0.0, offset=0.0):
        a = load(f); i0 = int(start * SR); i1 = len(s.buf) if end is None else int(end * SR)
        a = loop_to(np.roll(a, -int(offset * SR), axis=0), i1 - i0)
        s.buf[i0:i1] += fade(a, fin, fout) * vol
    def hit(s, f, vol, at):
        a = load(f); i0 = int(at * SR); a = a[:len(s.buf) - i0]; s.buf[i0:i0 + len(a)] += a * vol
def seq(parts, gap=1.0):
    g = np.zeros((int(gap * SR), 2), np.float32); out = []
    for p in parts: out += [p.buf, g]
    return np.concatenate(out[:-1])
def write(name, a):
    p = OUT + name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "libmp3lame", "-b:a", "160k", p], input=a.astype(np.float32).tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = [l for l in r.splitlines() if l.strip().startswith("I:")][-1].split()[1]
    print(name, f"{len(a)/SR:.1f}s", "I", I, "peak", round(20 * np.log10(np.abs(a).max() + 1e-9), 1))
m, s = NEW + "music/", NEW + "sfx/"
# A: Sorin's room (ch1d.rpy:43-59 / ch2a.rpy:20-24). Old = silence, new = amb_room + chandler's bell at 0.6
o = Mix(4); n = Mix(9); n.bed(s + "amb_room.ogg", 1.0, fin=3.0, fout=1.0); n.hit(s + "bell_far.ogg", 0.6, 3.5)
write("A_room_old_then_new.mp3", seq([o, n]))
# B: whoosh, round 3 (-11.3 LUFS) vs round 4 (-16.9), over booth_night at 0.55
o = Mix(5); o.bed(m + "booth_night.ogg", 0.55, offset=10, fout=0.5); o.hit(OLD + "whoosh.ogg", 1.0, 1.5); o.hit(OLD + "whoosh.ogg", 1.0, 3.2)
n = Mix(5); n.bed(m + "booth_night.ogg", 0.55, offset=10, fout=0.5); n.hit(s + "whoosh.ogg", 1.0, 1.5); n.hit(s + "whoosh.ogg", 1.0, 3.2)
write("B_whoosh_old_then_new.mp3", seq([o, n]))
# C: canal chase opening (ch2c.rpy:57-75). Old = stems at 0, whoosh + clang; new = perc 0.6 + whoosh + clang
o = Mix(6.5); o.hit(OLD + "whoosh.ogg", 1.0, 0.3); o.hit(s + "clang.ogg", 1.0, 3.0)
n = Mix(6.5); n.bed(m + "pier_fight_perc.ogg", 0.6, fin=0.3, fout=0.5); n.hit(s + "whoosh.ogg", 1.0, 0.3); n.hit(s + "clang.ogg", 1.0, 3.0)
write("C_chase_open_old_then_new.mp3", seq([o, n]))
# D: the bite (ch2b.rpy:137-203). Old = booth_night 0.55 + rain; new = echo_layer 0.4 + rain; heartbeat at 1.0
o = Mix(6.5); o.bed(m + "booth_night.ogg", 0.55, offset=20, fout=0.5); o.bed(s + "amb_rain_harbour.ogg", 1.0, fout=0.5); o.hit(s + "heartbeat.ogg", 1.0, 2.5)
n = Mix(6.5); n.bed(m + "echo_layer.ogg", 0.4, fin=1.5, fout=0.5); n.bed(s + "amb_rain_harbour.ogg", 1.0, fout=0.5); n.hit(s + "heartbeat.ogg", 1.0, 2.5)
write("D_bite_old_then_new.mp3", seq([o, n]))
# E: Night 3 gala floor (ch3b.rpy:109-178), new only: main_theme 0.5 + amb_gala 0.6, glass 0.4, the clock bell at 1.0
n = Mix(14); n.bed(m + "main_theme.ogg", 0.5, fin=3.0, fout=1.0); n.bed(s + "amb_gala.ogg", 0.6, fin=1.0, fout=1.0); n.hit(s + "glass.ogg", 0.4, 4.0); n.hit(s + "bell_far.ogg", 1.0, 9.0)
write("E_gala_floor_new.mp3", n.buf)
