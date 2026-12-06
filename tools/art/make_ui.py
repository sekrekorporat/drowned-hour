from PIL import Image, ImageDraw, ImageFilter, ImageFont
import random
G = "/work/vn/game/gui"; F = "/work/vn/game/fonts/"
random.seed(2)
def paper(w, h, base=(14, 20, 24), a=228):
    im = Image.new("RGBA", (w, h), base + (a,)); px = im.load()
    for k in range(w * h // 18):
        x, y = random.randrange(w), random.randrange(h); r, g, b, al = px[x, y]; v = random.randint(-6, 6); px[x, y] = (max(0, r + v), max(0, g + v), max(0, b + v), al)
    return im
# textbox (round 3): a 150 px band whose top 40 px fade to alpha 0, so no hard rule crosses the figures above it
def textband(w, h, fade=40, a=228):
    im = paper(w, h, a=a); px = im.load()
    for y in range(min(fade, h)):
        k = (y / fade) ** 1.6
        for x in range(w):
            r, g, b, al = px[x, y]; px[x, y] = (r, g, b, int(al * k))
    d = ImageDraw.Draw(im)
    d.line([(0, h - 8), (w, h - 8)], fill=(201, 168, 104, 90), width=1)
    return im
w, h = 1280, 150
tb = textband(w, h)
tb.save(G + "/textbox.png")
# namebox: a punched ticket
nb = paper(220, 44, (201, 168, 104), 245); d = ImageDraw.Draw(nb)
for y in (0, 44): 
    for x in range(10, 220, 16): d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(0, 0, 0, 0))
d.ellipse([196, 14, 212, 30], fill=(0, 0, 0, 0)); nb.save(G + "/namebox.png")
# choice buttons
for state, base, edge in (("idle", (20, 28, 32), (201, 168, 104, 140)), ("hover", (60, 44, 22), (240, 205, 130, 255))):
    cb = paper(820, 72, base, 236); d = ImageDraw.Draw(cb)
    d.rectangle([1, 1, 818, 70], outline=edge, width=2)
    for y in range(6, 66, 9): d.ellipse([744, y, 748, y + 4], fill=(0, 0, 0, 0))
    if state == "hover": d.ellipse([772, 26, 792, 46], fill=(0, 0, 0, 0))
    cb.save(G + f"/button/choice_{state}_background.png")
# NVL drift overlay: soft dark vignette instead of a box
nv = Image.new("RGBA", (1280, 720), (4, 8, 10, 0)); m = Image.new("L", (1280, 720), 0); d = ImageDraw.Draw(m)
d.rectangle([120, 40, 1160, 680], fill=190); m = m.filter(ImageFilter.GaussianBlur(90)); nv.putalpha(m); nv.save(G + "/nvl.png")
print("ui ok")
# phone variant (gui/phone/...): same ticket look at the phone sizes (screens.rpy reads these when variant "small")
import os
P = G + "/phone"
os.makedirs(P + "/button", exist_ok=True)
textband(1280, 240, fade=56).save(P + "/textbox.png")
Image.open(G + "/nvl.png").save(P + "/nvl.png")
for state in ("idle", "hover"):
    Image.open(G + f"/button/choice_{state}_background.png").resize((1240, 84), Image.LANCZOS).save(P + f"/button/choice_{state}_background.png")
print("phone ui ok")
# title menu panel (round 3): solid to x 260, then an eased fade to alpha 0 at x 420 (no hard edge on the right)
for path in (G + "/overlay/main_menu.png", P + "/overlay/main_menu.png"):
    ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); px = ov.load()
    for x in range(420):
        a = 204 if x < 260 else int(204 * (1 - ((x - 260) / 160.0)) ** 1.8)
        for y in range(720): px[x, y] = (0, 0, 0, a)
    ov.save(path)
print("title panel ok")
