import re,glob,os
import sys
D=(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","game","script"))+"/"
hitre=re.compile(r"cam_whip|cutin|cut_in|flash|shake|vpunch|hpunch|cam_pulse|impact_at")
sndre=re.compile(r"play (sound|sting|sfx|audio)|renpy.sound|sfx\(|play sound|impact\(|stem\(|fight_start|play music")
tot=0;miss=[]
for f in sorted(os.path.basename(x)[:-4] for x in glob.glob(D+"*.rpy")):
    L=open(D+f+".rpy").read().split("\n")
    for i,l in enumerate(L):
        s=l.strip()
        if s.startswith("#") or not hitre.search(s) or s.startswith(("define","transform","image")): continue
        if re.match(r'^(\w+\s+)?"', s): continue  # a prose/dialogue line that mentions a shake or flash, not a staged hit
        tot+=1
        win=L[max(0,i-2):i+3]
        if not any(sndre.search(w) for w in win): miss.append(f"{f}.rpy:{i+1} {s[:60]}")
print("staged hits",tot,"unsounded",len(miss)); print("\n".join(miss))
sys.exit(1 if miss else 0)
