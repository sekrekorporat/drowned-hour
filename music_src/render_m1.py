"""THE DROWNED HOUR, M1 cues. Composed here as note lists, rendered with sfizz_render through CC0 SFZ libraries
(VSCO2 CE, VCSL) + Salamander Grand (CC-BY 3.0). Uses PALE ATLAS's sfzrender.py (render_track). Output: game/audio/music/*.ogg
Main tide figure: D-C-A-G-F-D (descending, D minor)."""
import sys, os, subprocess
sys.path.insert(0, "/work/pale-atlas/music/src")
import numpy as np, soundfile as sf
import sfzrender as R
SR = R.SR
R.SFZ.update({
    "vln_spic": ("vsco2/ViolinEnsSpic.sfz", 12, -.4, .25, 0),
    "vc_spic": ("vsco2/CelloEnsSpic.sfz", 14, .35, .25, 0),
    "vla_trem": ("vsco2/ViolaEnsTrem.sfz", 8, .1, .5, 0),
    "vln_trem": ("vsco2/ViolinEnsTrem.sfz", 6, -.3, .5, 0),
    "timp": ("vsco2/Timpani.sfz", 10, 0, .3, 0),
    "glock": ("vsco2/Glockenspiel.sfz", 4, .2, .5, 0),
    "bells": ("vsco2/TubularBells.sfz", 6, 0, .55, 0),
    "clar": ("vsco2/ClarinetSus.sfz", 12, -.1, .4, 0),
    "cb_pizz": ("vsco2/ContrabassPizz.sfz", 16, .4, .3, 0),
    "psaltery": (R.VC + "Chordophones/Zithers/Psaltery, Bowed and Plucked - Pluck.sfz", 14, .3, .4, 0),
    "solo_cello": ("vsco2/CelloEnsSusVib-Quiet.sfz", 16, .1, .4, 0),
})
OUT = "/work/vn/game/audio/music"; WORK = "/work/vn/music_src/wav"; os.makedirs(WORK, exist_ok=True)
NAMES = {"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}
def m(s):  # "D5" "Bb3" "F#4"
    k = NAMES[s[0]]; i = 1
    while s[i] in "b#": k += -1 if s[i]=="b" else 1; i += 1
    return 12*(int(s[i:])+1)+k

def reverb_ir(sec=2.8, seed=3):
    rng = np.random.default_rng(seed); n = int(sec*SR); t = np.arange(n)/SR
    ir = rng.standard_normal((n,2)).astype(np.float32) * np.exp(-t*3.2/sec*2.2)[:,None]
    # darken
    from scipy.signal import lfilter
    ir = lfilter([0.25],[1,-0.75], ir, axis=0).astype(np.float32)
    ir[:int(0.012*SR)] = 0
    return ir / np.sqrt((ir**2).sum())*0.9
IR = reverb_ir()
def mix(tracks, total):
    from scipy.signal import fftconvolve
    dry = np.zeros((total,2),np.float32); send = np.zeros((total,2),np.float32)
    for notes, inst, g in tracks:
        if not notes: continue
        d, s = R.render_track(notes, inst, total, gain_db=g); dry += d; send += s
    wet = np.stack([fftconvolve(send[:,c], IR[:,c])[:total] for c in range(2)],1)
    return dry + wet*1.2

def write(name, x, loop=True, lufs=-18.0):
    pk = np.max(np.abs(x)) + 1e-9
    rms = np.sqrt(np.mean(x**2)) + 1e-9
    g = min(10**(lufs/20)/rms, 0.89/pk)
    x = (x*g).astype(np.float32)
    if loop:  # 40 ms crossfade of tail into head
        f = int(0.04*SR); r = np.linspace(0,1,f)[:,None]; x[:f] = x[:f]*r + x[-f:]*(1-r); x = x[:-f]
    w = f"{WORK}/{name}.wav"; sf.write(w, x, SR)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",w,"-c:a","libvorbis","-q:a","4",f"{OUT}/{name}.ogg"],check=True)
    print(name, round(len(x)/SR,1), "s")

def beats(bpm): return 60.0/bpm
CH = {"Dm":["D3","A3","D4","F4"],"Bb":["Bb2","F3","Bb3","D4"],"F":["F2","C3","A3","C4"],"C":["C3","G3","C4","E4"],
      "Gm":["G2","D3","G3","Bb3"],"A":["A2","E3","A3","C#4"],"Am":["A2","E3","A3","C4"],"Dm/C":["C3","A3","D4","F4"]}

def main_theme():
    b = beats(66); bars = ["Dm","Bb","F","C","Dm","Gm","Bb","A"]*2 + ["Dm","Bb","Gm","A","Dm"]
    total = int((len(bars)*4+6)*b*SR)
    lh=[]; rh=[]; pad=[]; bass=[]; vc=[]
    for i,c in enumerate(bars):
        t0 = i*4*b; ns = CH[c]
        pat = [ns[0],ns[1],ns[2],ns[3],ns[2],ns[1],ns[2],ns[1]]
        for k,p in enumerate(pat): lh.append((t0+k*b/2, b*0.9, m(p)-(0 if i<16 else 0), 46+ (6 if k==0 else 0)))
        if 8 <= i < 20: pad.append((t0, 4*b, m(ns[1])+12, 52)); pad.append((t0, 4*b, m(ns[3]), 48))
        if i >= 4: bass.append((t0, 4*b, m(ns[0])-12, 50))
    # melody: the tide figure and its answer, (beat offset, dur beats, note, vel)
    phrase = [(0,2,"D5"),(2,1,"C5"),(3,1,"A4"),(4,2,"G4"),(6,1,"F4"),(7,1,"D4"),(8,3,"F4"),(11,1,"G4"),(12,4,"A4"),
              (16,2,"D5"),(18,1,"C5"),(19,1,"A4"),(20,2,"G4"),(22,1,"F4"),(23,1,"D4"),(24,2,"E4"),(26,2,"G4"),(28,4,"C#5")]
    for rep, (off, oct, vel) in enumerate([(0,0,62),(32,0,70),(64,0,58)]):
        for (s,d,p) in phrase: rh.append(((off+s)*b, d*b*0.95, m(p)+oct, vel))
    for (s,d,p) in phrase[:9]: vc.append(((32+s)*b, d*b, m(p)-12, 58))
    rh.append((96*b, 6*b, m("D5"), 54)); rh.append((96*b, 6*b, m("A4"), 44)); lh.append((96*b, 6*b, m("D3"), 50)); lh.append((96*b,6*b,m("D2"),46))
    x = mix([(lh,"salamander",-3),(rh,"salamander",0),(pad,"violins_q",-6),(bass,"celli_q",-4),(vc,"solo_cello",-2)], total)
    write("main_theme", x, loop=False)

def booth_night():
    b = beats(56); bars = ["Dm","Dm/C","Bb","A"]*4
    total = int(len(bars)*4*b*SR); notes=[]
    rng = np.random.default_rng(7)
    for i,c in enumerate(bars):
        t0 = i*4*b; ns = CH[c]
        notes.append((t0, 3.8*b, m(ns[0])-12, 40)); notes.append((t0+1*b, 2.8*b, m(ns[2]), 32))
        notes.append((t0+2*b, 1.8*b, m(ns[3]), 30))
        if i % 2 == 1:  # fragments of the tide figure, high and far
            fig = ["D6","C6","A5","G5","F5","D5"]; k = int(rng.integers(0,3))
            for j,p in enumerate(fig[k:k+3]): notes.append((t0+ (2.5+j*0.5)*b, 1.2*b, m(p), 28))
    pad = [(0, len(bars)*4*b, m("D3"), 30)]
    x = mix([(notes,"salamander",0),(pad,"celli_q",-14)], total)
    write("booth_night", x)

def echo_layer():
    b = beats(60); total = int(32*b*SR); n=[]; g=[]
    fig = ["D5","C5","A4","G4","F4","D4"]
    for k in range(8):
        for j,p in enumerate(fig): n.append(((k*4+j*0.5)*b, 1.5*b, m(p), 38))
        g.append(((k*4+3)*b, 1*b, m(fig[k%6])+12, 30))
    x = mix([(n,"salamander",0),(g,"glock",-6)], total)
    x = x[::-1].copy()  # reversed piano: the swell before each note
    tr = mix([([(0,32*b,m("A5"),30),(0,32*b,m("D6"),26)],"vln_trem",-12)], total)
    write("echo_layer", x*0.9 + tr*0.5)

def pier_fight():
    bpm = 132; b = beats(bpm); nb = 32; total = int(nb*4*b*SR)
    perc=[]; strs=[]; lead=[]; low=[]
    prog = ["Dm","Dm","Bb","A"]*8
    for i in range(nb):
        t0 = i*4*b
        for k,(o,v) in enumerate([(0,100),(1.5,70),(2,92),(3,64),(3.5,80)]): perc.append((t0+o*b, 0.3*b, 48 if k!=2 else 52, v))
        if i % 4 == 3: perc.append((t0+3.75*b, 0.2*b, 55, 90))
        if i % 8 == 0: low.append((t0, 2*b, m("D2"), 100))
        ns = CH[prog[i]]
        for k in range(8):
            p = [ns[0],ns[1],ns[2],ns[1]][k%4]
            strs.append((t0+k*b/2, b*0.4, m(p)+12, 78 if k%2==0 else 62))
            strs.append((t0+k*b/2, b*0.4, m(ns[0]), 70))
    fig = ["D4","C4","A3","G3","F3","D3"]
    for ph in range(4):
        base = (ph*8+0)*4*b if ph % 2 == 0 else None
        t0 = (ph*8)*4*b
        for j,p in enumerate(fig): lead.append((t0+j*2*b, 2*b*0.95, m(p), 88))
        lead.append((t0+12*b, 4*b, m("E3"), 84)); lead.append((t0+16*b, 8*b, m("F3"), 86)); lead.append((t0+24*b, 8*b, m("E3"), 90))
    P = mix([(perc,"frame_drum",0),(low,"timp",-2)], total)
    S = mix([(strs,"vln_spic",-2),([(s,d,p-12,v) for (s,d,p,v) in strs[1::2]],"vc_spic",-3)], total)
    L = mix([(lead,"celli",0)], total)
    full = P + S + L
    pk = np.max(np.abs(full)); rms = np.sqrt(np.mean(full**2)); g = min(10**(-16/20)/rms, 0.89/pk)
    for nm, x in (("pier_fight_perc",P),("pier_fight_str",S),("pier_fight_lead",L)):
        y = (x*g).astype(np.float32); sf.write(f"{WORK}/{nm}.wav", y, SR)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{WORK}/{nm}.wav","-c:a","libvorbis","-q:a","4",f"{OUT}/{nm}.ogg"],check=True)
        print(nm, round(len(y)/SR,1))

def noodle_barge():
    b = beats(96); bars = ["F","C","Dm","Bb","F","C","Bb","C"]*2
    total = int(len(bars)*4*b*SR); harp=[]; mel=[]; bass=[]
    for i,c in enumerate(bars):
        t0 = i*4*b; ns = CH[c]
        for k,p in enumerate([ns[0],ns[2],ns[3],ns[2],ns[1],ns[2],ns[3],ns[2]]): harp.append((t0+k*b/2, b, m(p)+12, 58 if k%2==0 else 48))
        bass.append((t0, 1.8*b, m(ns[0])-12, 64)); bass.append((t0+2*b, 1.8*b, m(ns[1])-12, 56))
    tune = [(0,1,"A4"),(1,1,"C5"),(2,2,"D5"),(4,1,"C5"),(5,1,"A4"),(6,2,"G4"),(8,1,"F4"),(9,1,"G4"),(10,1,"A4"),(11,1,"D5"),(12,4,"C5"),
            (16,1,"A4"),(17,1,"C5"),(18,2,"D5"),(20,1,"F5"),(21,1,"E5"),(22,2,"D5"),(24,1,"C5"),(25,1,"A4"),(26,2,"G4"),(28,4,"F4")]
    for off in (0,32):
        for (s,d,p) in tune: mel.append(((off+s)*b, d*b*0.9, m(p), 66 if off else 60))
    x = mix([(harp,"harp_folk",-2),([(s,d,p,v) for (s,d,p,v) in mel if s < 32*b],"clar",-3),([(s,d,p,v) for (s,d,p,v) in mel if s >= 32*b],"recorder",-4),(bass,"celli_pizz",-2)], total)
    write("noodle_barge", x)

def wren_waltz():
    b = beats(108); bars = ["Dm","Gm","A","Dm","Bb","Gm","A","A"]*2
    total = int(len(bars)*3*b*SR); acc=[]; mel=[]
    for i,c in enumerate(bars):
        t0 = i*3*b; ns = CH[c]
        acc.append((t0, b*0.9, m(ns[0]), 54)); acc.append((t0+b, b*0.6, m(ns[2]), 40)); acc.append((t0+2*b, b*0.6, m(ns[3]), 40))
    tune = [(0,2,"A5"),(2,1,"F5"),(3,2,"G5"),(5,1,"Bb5"),(6,3,"A5"),(9,3,"E5"),(12,2,"F5"),(14,1,"D5"),(15,2,"G5"),(17,1,"F5"),(18,3,"E5"),(21,3,"C#5")]
    for off in (0,24):
        for (s,d,p) in tune: mel.append(((off+s)*b, d*b*0.9, m(p)+(12 if off else 0), 60))
    x = mix([(acc,"harp",-2),(mel,"glock",-2),([(s,d,p-12,v-10) for (s,d,p,v) in mel],"psaltery",-6)], total)
    # music-box detune: resample by 0.4%
    idx = np.arange(0, len(x)-1, 1.004); x = np.stack([np.interp(idx, np.arange(len(x)), x[:,c]) for c in range(2)],1).astype(np.float32)
    write("wren_waltz", x)

def stings():
    b = beats(60); total = int(5*SR)
    s = [(0,0.5,m("D3"),90),(0.6,0.5,m("C3"),86),(1.2,2.2,m("A2"),94)]
    x = mix([(s,"clar",0),([(0,0.3,m("D2"),110),(1.2,0.3,m("A1"),110)],"cb_pizz",0)], total)
    write("sting_count", x, loop=False, lufs=-16)
    total = int(14*SR)
    x = mix([([(0,10,m("D4"),100),(4,8,m("A3"),70)],"bells",0),([(0,13,m("D2"),70),(0,13,m("A2"),50)],"basses",-6)], total)
    write("bad_end", x, loop=False, lufs=-17)

if __name__ == "__main__":
    which = sys.argv[1:] or ["main_theme","booth_night","echo_layer","pier_fight","noodle_barge","wren_waltz","stings"]
    for w in which: globals()[w]()
