"""Round 3 visual briefs (LEAD 02). Annotates the LEAD's own round 2 shots and draws one framing diagram.
Run: python3 brief.py  (reads ../../iter_02/shots/eval/*.png, writes *.jpg here). No reference frames in here."""
from PIL import Image, ImageDraw, ImageFont
import os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "iter_02", "shots", "eval")
OUT = os.path.dirname(os.path.abspath(__file__))
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
F, FS = font(22), font(18)
RED, YEL, GRN = (255, 80, 70), (255, 220, 90), (120, 230, 140)
def note(d, xy, text, col=YEL, f=None):
    f = f or F
    x, y = xy
    w = max(d.textlength(l, font=f) for l in text.split("\n")); h = (f.size + 6) * len(text.split("\n"))
    d.rectangle([x - 6, y - 4, x + w + 6, y + h + 2], fill=(0, 0, 0))
    d.multiline_text((x, y), text, fill=col, font=f, spacing=6)

# 1. dialogue: current (left) + framing diagram (right)
cur = Image.open(os.path.join(E, "dialogue.png")).convert("RGB")
d = ImageDraw.Draw(cur)
d.rectangle([232, 128, 368, 218], outline=RED, width=3)
note(d, (380, 120), "head about 60 px of 720 (8 %)\ntwo dots for a face", RED)
d.rectangle([2, 532, 1277, 717], outline=RED, width=3)
note(d, (700, 600), "text box 188 px = 26 % of the frame,\nopaque, hard gold rule; legs run behind it", RED)
note(d, (20, 20), "NOW (round 2, b6b7660): full-length figure, far camera", YEL)
tgt = Image.open(os.path.join(E, "dialogue.png")).convert("RGB")
bg = tgt.crop((420, 0, 1280, 520)).resize((1280, 774)).crop((0, 0, 1280, 720))  # the painting without the old figure/box
t = Image.new("RGB", (1280, 720)); t.paste(bg)
d = ImageDraw.Draw(t, "RGBA")
INK = (13, 20, 28, 255); RIM = (238, 178, 90, 255)
# bust: shoulders, neck, head, cap. Diagram of SIZE and PLACEMENT only.
d.polygon([(150, 720), (190, 470), (300, 420), (470, 420), (590, 470), (640, 720)], fill=INK, outline=RIM)
d.polygon([(345, 430), (350, 370), (430, 370), (435, 430)], fill=INK)
d.ellipse([300, 190, 480, 400], fill=INK, outline=RIM, width=3)            # head 210 px
d.polygon([(285, 215), (330, 150), (470, 150), (560, 215), (480, 228), (300, 228)], fill=INK, outline=RIM)  # cap
d.polygon([(330, 420), (450, 420), (470, 560), (410, 610), (345, 560)], fill=(62, 140, 92, 255))  # scarf accent
for ex in (350, 420):
    d.ellipse([ex, 285, ex + 34, 303], fill=(240, 200, 120, 255)); d.ellipse([ex + 11, 287, ex + 25, 301], fill=INK)
    d.line([(ex - 4, 272), (ex + 38, 266)], fill=(238, 178, 90, 255), width=3)                # brow
d.line([(372, 352), (412, 348)], fill=(238, 178, 90, 255), width=3)                           # mouth
# text box 150 px with a 40 px fade
for i in range(40):
    d.rectangle([0, 570 + i, 1280, 571 + i], fill=(12, 18, 24, int(235 * i / 40)))
d.rectangle([0, 610, 1280, 720], fill=(12, 18, 24, 235))
d = ImageDraw.Draw(t)
d.text((150, 625), "She takes my receipt from the counter (I sign for breakfast on the days I'm", fill=(232, 220, 192), font=font(24))
d.text((150, 658), "short, which is most days) and squints at it.", fill=(232, 220, 192), font=font(24))
d.line([(660, 190), (660, 400)], fill=GRN, width=3); note(d, (675, 250), "head chin-to-crown >= 150 px\n(here 210): eyes + brow + mouth", GRN)
d.line([(0, 570), (1280, 570)], fill=GRN, width=1); note(d, (700, 480), "box <= 150 px, top 40 px fades to 0;\nfigure cut at the chest by the box", GRN)
note(d, (20, 20), "TARGET FRAMING (diagram of size and placement, NOT the art bar)", GRN)
note(d, (700, 60), "bust figure 0.18-0.30 of frame width from the left,\nshoulders >= 400 px wide, rim light on the lamp side,\n2 expressions per lead (neutral + one that fits them)", GRN, FS)
pair = Image.new("RGB", (2560 + 12, 720), (0, 0, 0)); pair.paste(cur, (0, 0)); pair.paste(t, (1292, 0))
pair.resize((1920, 540)).save(os.path.join(OUT, "pair_dialogue_bust.jpg"), quality=88)

# 2. SP2
im = Image.open(os.path.join(E, "sp2.png")).convert("RGB"); d = ImageDraw.Draw(im)
d.ellipse([960, 330, 1090, 700], outline=RED, width=4)
note(d, (820, 215), "crane_far (x=0.82) stands inside Ione's coat:\nreads as a ghost glued to her; legs show\nthrough the text box. Move to x 0.10-0.18\nunder a lamp, or hide during the lunge.", RED, FS)
note(d, (30, 470), "wide tableau only: add 2 close cuts\n(1) Ione's eyes + lance streak across the full width\n(2) the barb through a wrist mark", YEL, FS)
note(d, (20, 20), "SP2 NOW: reads as a fight; figures small, one overlap", YEL)
im.save(os.path.join(OUT, "cur_sp2_annotated.jpg"), quality=88)

# 3. forecast
im = Image.open(os.path.join(E, "forecast.png")).convert("RGB"); d = ImageDraw.Draw(im)
d.ellipse([700, 0, 760, 130], outline=RED, width=4); note(d, (790, 30), "lance reads as a rope\nfrom the top edge:\nshow shaft + barb\nheld at an angle", RED, FS)
d.ellipse([270, 140, 840, 500], outline=RED, width=3); note(d, (60, 90), "body floats above the boards,\nlimbs like a flying figure:\nlay it ON the planks, lower third", RED, FS)
d.rectangle([145, 340, 320, 500], outline=RED, width=3); note(d, (330, 470), "Bollard Nine reads as a top hat: squat iron post\nwith a cross-pin and a painted 9", RED, FS)
note(d, (20, 20), "FORECAST NOW: body + standing figure readable, 3 misreads", YEL)
im.save(os.path.join(OUT, "cur_forecast_annotated.jpg"), quality=88)

# 4. NVL
im = Image.open(os.path.join(E, "nvl.png")).convert("RGB"); d = ImageDraw.Draw(im)
d.rectangle([300, 160, 1000, 620], outline=YEL, width=3)
note(d, (320, 180), "NVL NOW: one sentence on the same wide background.\nTARGET: a full-frame close-up insert under the passage\n(the thing the sentence is about), darkened to 35-55 %,\ntext top-left as now. Insert kit: 8 images 1280x720,\nsubject >= 40 % of frame height, same paper-cut palette.", YEL, FS)
im.save(os.path.join(OUT, "cur_nvl_annotated.jpg"), quality=88)

# 5. skit + choice
im = Image.open(os.path.join(E, "skit.png")).convert("RGB"); d = ImageDraw.Draw(im)
d.rectangle([860, 395, 1100, 718], outline=RED, width=3)
note(d, (560, 330), "Wren: head top at 55 % of the frame, body behind\nthe box. Bust size like the leads, on a counter.", RED, FS)
im.save(os.path.join(OUT, "cur_skit_annotated.jpg"), quality=88)
print("ok")
