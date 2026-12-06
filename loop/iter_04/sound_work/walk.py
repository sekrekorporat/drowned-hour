# SOUND 04: label-graph walk (follows jumps and menu branches instead of file order).
# Tracks music/amb/echo/stems per path; a say-line is "silent" if it is reached with no bed on some path.
# Usage: python3 walk.py <game_root> [start_label]
import re, sys, os, collections, json
root = sys.argv[1] if len(sys.argv) > 1 else "/work/vn-wt/meval04/game"
start = sys.argv[2] if len(sys.argv) > 2 else "start"
labels = {}; order = []  # label -> (file, [(lineno, indent, text)])
for dp, _, fs in os.walk(root):
    for fn in sorted(fs):
        if not fn.endswith(".rpy"): continue
        p = os.path.join(dp, fn); cur = None
        for n, l in enumerate(open(p, encoding="utf-8"), 1):
            s = l.strip()
            if not s or s.startswith("#"): continue
            ind = len(l) - len(l.lstrip())
            m = re.match(r"label (\w+)", s)
            if m and ind == 0:
                cur = m.group(1); labels[cur] = (os.path.relpath(p, root), []); order.append(cur); continue
            if ind == 0: cur = None; continue
            if cur: labels[cur][1].append((n, ind, s))
nxt = {order[i]: order[i+1] for i in range(len(order)-1) if labels[order[i]][0] == labels[order[i+1]][0]}
SAY = re.compile(r'^(\w+\s+)?(\w+\s+)?"')
NOT = ("play", "stop", "label", "menu", "jump", "call", "show", "scene", "define", "image", "with", "hide", "$", "window", "pause", "if", "elif", "else", "default", "return", "voice", "queue", "nvl", "python", "init", "transform", "screen", "style")
def key(st):
    parts = [k + ":" + os.path.basename(v).replace(".ogg", "") for k, v in (("m", st["music"]), ("a", st["amb"]), ("e", st["echo"])) if v]
    if st["stems"]: parts.append("stems")
    return " ".join(parts) or "SILENT"
silent = {}; heard = collections.defaultdict(set); seen = set(); bed_by_line = collections.defaultdict(set)
music_starts = collections.Counter()
stack = [(start, dict(music=None, amb=None, echo=None, stems=False))]
steps = 0
while stack and steps < 200000:
    lab, st = stack.pop(); steps += 1
    if lab not in labels: continue
    k = (lab, key(st))
    if k in seen: continue
    seen.add(k); st = dict(st)
    f, lines = labels[lab]
    if lab.startswith("skit_"): st.update(music="audio/music/wren_waltz.ogg", amb=None, echo=None, stems=False)
    base = lines[0][1] if lines else 4
    ended = False
    for n, ind, s in lines:
        m = re.match(r"play (music|amb|echo) \"?([^\" ]+)", s)
        if m: st[m.group(1)] = m.group(2)
        m = re.match(r"stop (music|amb|echo)", s)
        if m: st[m.group(1)] = None
        if "fight_start()" in s: st["stems"] = True
        if "fight_stop(" in s: st["stems"] = False
        if "dh_audio_restore" in s: pass
        if SAY.match(s) and not s.startswith(NOT) and not s.endswith(":"):
            kk = key(st); bed_by_line[(f, n)].add(kk)
            heard[(f, lab)].add(n)
        m = re.match(r"call badend\(\"?(BE\d+)", s)
        if m:
            stack.append(("skit_" + m.group(1), st))
            if ind == base: ended = True; break
        m = re.match(r"jump (\w+)", s)
        if m:
            stack.append((m.group(1), st))
            if ind == base: ended = True; break
        m = re.match(r"call (\w+)", s)
        if m and m.group(1) != "badend": stack.append((m.group(1), st))
        if s == "return" and ind == base: ended = True; break
    if not ended and lab in nxt: stack.append((nxt[lab], st))
sil = sorted([fl for fl, ks in bed_by_line.items() if "SILENT" in ks])
tot = len(bed_by_line)
byl = collections.Counter()
for (f, n) in sil:
    lab = max([l for l in labels if labels[l][0] == f and labels[l][1] and labels[l][1][0][0] <= n], key=lambda l: labels[l][1][0][0], default="?")
    byl[(f, lab)] += 1
for (f, lab), c in sorted(byl.items()): print(f"{f:22s} {lab:26s} silent {c}")
print("say-lines reached", tot, "silent on some path", len(sil))
open("walk_silent.txt", "w").write("\n".join(f"{f}:{n} {' | '.join(sorted(bed_by_line[(f,n)]))}" for f, n in sil))
json.dump({f"{f}:{n}": sorted(v) for (f, n), v in bed_by_line.items()}, open("walk_beds.json", "w"))
