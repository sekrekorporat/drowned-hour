from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance
W,H=1280,720
bg=Image.open('/work/vn/game/images/bg/canal_night_wide.jpg').convert('RGB')
bw,bh=bg.size; s=max(W/bw,H/bh)*1.08; bg=bg.resize((int(bw*s),int(bh*s))); bg=bg.crop((60,20,60+W,20+H))
bg=ImageEnhance.Brightness(bg).enhance(0.85).filter(ImageFilter.GaussianBlur(1.2))
# figure mask (Ione: long ferry coat, high collar, bobbed hair, lance)
S=3; fw,fh=520*S,700*S
m=Image.new('L',(fw,fh),0); d=ImageDraw.Draw(m)
P=lambda pts:[(x*S,y*S) for x,y in pts]
d.ellipse(P([(215,40),(295,135)]),fill=255)                       # head
d.polygon(P([(205,70),(222,38),(262,26),(296,44),(306,96),(300,140),(286,118),(290,80),(250,60),(222,84),(214,132),(204,120)]),fill=255) # hair bob
d.polygon(P([(232,125),(278,125),(284,150),(226,150)]),fill=255)   # neck/collar
d.polygon(P([(206,140),(300,140),(352,168),(372,300),(380,430),(366,440),(350,330),(338,250),(344,520),(372,700),(150,700),(176,520),(180,250),(160,330),(120,420),(104,410),(140,300),(160,170)]),fill=255) # coat w/ arms
d.polygon(P([(196,140),(228,150),(214,190),(182,160)]),fill=255); d.polygon(P([(308,140),(276,150),(292,190),(322,160)]),fill=255) # lapels
d.line(P([(70,690),(430,10)]),fill=255,width=5*S)                  # lance shaft
d.polygon(P([(430,10),(446,-20+30),(418,44),(408,40)]),fill=255)   # barb
d.ellipse(P([(96,396),(128,428)]),fill=255)                        # hand on shaft
m=m.resize((520,700),Image.LANCZOS)
body=Image.new('RGBA',(520,700),(13,20,30,255)); 
# inner fold lines + coat detail
dd=ImageDraw.Draw(body)
for x0,y0,x1,y1 in [(262,150,258,700),(215,330,200,700),(310,330,322,700),(200,250,330,250)]:
    dd.line((x0,y0,x1,y1),fill=(28,40,56,255),width=2)
for y in (290,340,390,440): dd.ellipse((268,y,276,y+8),fill=(196,150,70,255))   # brass buttons
dd.rectangle((225,232,255,246),fill=(210,170,90,255))                         # ticket punch plate
dd.ellipse((236,84,244,90),fill=(240,190,90,255)); dd.ellipse((266,84,274,90),fill=(240,190,90,255))  # eyes
# rim light: mask minus mask shifted right
sh=ImageChops.offset(m,5,2); rim=ImageChops.subtract(m,sh).filter(ImageFilter.GaussianBlur(0.8))
rimc=Image.new('RGBA',(520,700),(238,178,90,255)); body.paste(rimc,(0,0),rim)
sh2=ImageChops.offset(m,-3,0); rim2=ImageChops.subtract(m,sh2).point(lambda v:v*0.45)
body.paste(Image.new('RGBA',(520,700),(90,150,170,255)),(0,0),rim2)
body.putalpha(m)
fig=body.resize((int(520*1.02),int(700*1.02)),Image.LANCZOS)
out=bg.convert('RGBA')
# ground shadow + glow behind figure
glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow); g.ellipse((640,120,1120,760),fill=(230,170,80,38)); out=Image.alpha_composite(out,glow.filter(ImageFilter.GaussianBlur(60)))
out.alpha_composite(fig,(640,30))
# foreground prop layer: railing + lamp post (blurred, parallax layer)
fgl=Image.new('RGBA',(W,H),(0,0,0,0)); f=ImageDraw.Draw(fgl)
f.rectangle((0,560,520,574),fill=(6,9,13,255))
for x in range(20,520,62): f.rectangle((x,560,x+9,720),fill=(6,9,13,255)); f.ellipse((x-5,548,x+14,566),fill=(6,9,13,255))
f.rectangle((120,60,134,720),fill=(6,9,13,255)); f.polygon([(100,60),(154,60),(144,20),(110,20)],fill=(6,9,13,255)); f.ellipse((112,26,142,56),fill=(250,200,110,255))
fgl=fgl.filter(ImageFilter.GaussianBlur(2.2)); out=Image.alpha_composite(out,fgl)
halo=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(halo).ellipse((47,-40,207,120),fill=(250,200,110,90)); out=Image.alpha_composite(out,halo.filter(ImageFilter.GaussianBlur(30)))
# textbox
tb=Image.new('RGBA',(W,H),(0,0,0,0)); t=ImageDraw.Draw(tb); t.rectangle((0,535,W,H),fill=(8,14,20,225)); t.line((0,535,W,535),fill=(196,150,70,255),width=2)
out=Image.alpha_composite(out,tb); t=ImageDraw.Draw(out)
try:
    f1=ImageFont.truetype('/work/vn/game/fonts/CormorantGaramond-Medium.ttf',29); f2=ImageFont.truetype('/work/vn/game/fonts/IBMPlexMono-Medium.ttf',19)
except Exception as e:
    import glob; fs=glob.glob('/work/vn/game/fonts/*.ttf'); print(fs); f1=ImageFont.truetype(fs[0],29); f2=ImageFont.truetype(fs[-1],19)
t.rectangle((60,515,160,553),fill=(196,150,70,255)); t.text((78,523),"IONE",font=f2,fill=(10,14,20,255))
t.text((200,575),"“You're standing where the water was. Don't do that again.”",font=f1,fill=(232,226,210,255))
t.text((1168,24),"02:51",font=f2,fill=(220,170,80,255))
out.convert('RGB').save('target_dialogue_mock.jpg',quality=88)
