from PIL import Image, ImageDraw, ImageFilter, ImageFont
import random
G = "/work/vn/game/gui"; F = "/work/vn/game/fonts/"
random.seed(2)
def paper(w, h, base=(14, 20, 24), a=228):
    im = Image.new("RGBA", (w, h), base + (a,)); px = im.load()
    for k in range(w * h // 18):
        x, y = random.randrange(w), random.randrange(h); r, g, b, al = px[x, y]; v = random.randint(-6, 6); px[x, y] = (max(0, r + v), max(0, g + v), max(0, b + v), al)
    return im
# textbox: ticket band with perforated top edge
w, h = 1280, 200
tb = paper(w, h); d = ImageDraw.Draw(tb)
for x in range(8, w, 22): d.ellipse([x - 5, -5, x + 5, 5], fill=(0, 0, 0, 0))
d.line([(0, 12), (w, 12)], fill=(201, 168, 104, 200), width=2); d.line([(0, h - 8), (w, h - 8)], fill=(201, 168, 104, 90), width=1)
d.line([(170, 26), (170, h - 20)], fill=(201, 168, 104, 60), width=1)
fs = ImageFont.truetype(F + "IBMPlexMono-Regular.ttf", 12)
d.text((24, h - 30), "PIER NINE · NIGHT FERRY · ADMIT ONE", font=fs, fill=(201, 168, 104, 120))
tb.save(G + "/textbox.png")
# namebox: a punched ticket
nb = paper(220, 44, (201, 168, 104), 245); d = ImageDraw.Draw(nb)
for y in (0, 44): 
    for x in range(10, 220, 16): d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(0, 0, 0, 0))
d.ellipse([196, 14, 212, 30], fill=(0, 0, 0, 0)); nb.save(G + "/namebox.png")
# choice buttons
for state, base, edge in (("idle", (20, 28, 32), (201, 168, 104, 140)), ("hover", (60, 44, 22), (240, 205, 130, 255))):
    cb = paper(820, 54, base, 236); d = ImageDraw.Draw(cb)
    d.rectangle([1, 1, 818, 52], outline=edge, width=2)
    for y in range(6, 50, 9): d.ellipse([744, y, 748, y + 4], fill=(0, 0, 0, 0))
    if state == "hover": d.ellipse([772, 17, 792, 37], fill=(0, 0, 0, 0))
    cb.save(G + f"/button/choice_{state}_background.png")
# NVL drift overlay: soft dark vignette instead of a box
nv = Image.new("RGBA", (1280, 720), (4, 8, 10, 0)); m = Image.new("L", (1280, 720), 0); d = ImageDraw.Draw(m)
d.rectangle([120, 40, 1160, 680], fill=190); m = m.filter(ImageFilter.GaussianBlur(90)); nv.putalpha(m); nv.save(G + "/nvl.png")
print("ui ok")
# phone variant (gui/phone/...): same ticket look at the phone sizes (screens.rpy reads these when variant "small")
import os
P = G + "/phone"
os.makedirs(P + "/button", exist_ok=True)
Image.open(G + "/textbox.png").resize((1280, 240), Image.LANCZOS).save(P + "/textbox.png")
Image.open(G + "/nvl.png").save(P + "/nvl.png")
for state in ("idle", "hover"):
    Image.open(G + f"/button/choice_{state}_background.png").resize((1240, 70), Image.LANCZOS).save(P + f"/button/choice_{state}_background.png")
print("phone ui ok")
