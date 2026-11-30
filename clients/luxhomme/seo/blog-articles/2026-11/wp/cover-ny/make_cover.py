import io, math, random, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageChops
random.seed(2027)
W, H = 2400, 1000
U = "https://luxhomme.store/wp-content/uploads/"
def load(p):
    return Image.open(io.BytesIO(urllib.request.urlopen(U + p, timeout=90).read())).convert("RGBA")
def trim(im):
    return im.crop(im.split()[-1].getbbox())

# фон: тёмная хвоя с тёплым светом за техникой
bg = Image.new("RGB", (W, H), (24, 40, 30))
glow = Image.new("L", (W, H), 0); g = ImageDraw.Draw(glow)
g.ellipse((700, 150, 1900, 1150), fill=255); glow = glow.filter(ImageFilter.GaussianBlur(260))
warm = Image.new("RGB", (W, H), (92, 78, 46)); bg = Image.composite(warm, bg, glow.point(lambda v: int(v * 0.75)))
vign = Image.new("L", (W, H), 0); ImageDraw.Draw(vign).rectangle((0, 0, W, H), fill=0)
# поверхность стола
table = Image.new("L", (W, H), 0); ImageDraw.Draw(table).rectangle((0, 730, W, H), fill=255); table = table.filter(ImageFilter.GaussianBlur(30))
bg = Image.composite(Image.new("RGB", (W, H), (38, 32, 26)), bg, table.point(lambda v: int(v * 0.8)))

# боке: мягкие огни
bok = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bok)
cols = [(232, 196, 120), (255, 236, 190), (214, 120, 90), (255, 214, 140)]
for _ in range(70):
    x = random.randint(0, W); y = random.randint(120, 720); r = random.choice([14, 18, 24, 32, 44, 60])
    if 820 < x < 1650 and 300 < y < 800: continue
    c = random.choice(cols); bd.ellipse((x - r, y - r, x + r, y + r), fill=c + (random.randint(40, 120),))
bok = bok.filter(ImageFilter.GaussianBlur(10))
base = bg.convert("RGBA"); base.alpha_composite(bok)

# гирлянда: два провисающих провода с лампочками
gar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gar)
lights = []
for (x0, x1, sag, y0) in ((-60, 1250, 120, 150), (1150, 2460, 110, 140)):
    pts = []
    for i in range(101):
        t = i / 100; x = x0 + (x1 - x0) * t; y = y0 + sag * 4 * t * (1 - t); pts.append((x, y))
    gd.line(pts, fill=(30, 26, 20, 255), width=5)
    for i in range(4, 100, 8):
        lights.append(pts[i])
lc = [(255, 205, 110), (226, 80, 60), (255, 244, 214), (120, 190, 110)]
glowl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gl = ImageDraw.Draw(glowl)
for k, (x, y) in enumerate(lights):
    c = lc[k % 4]; gl.ellipse((x - 34, y - 14, x + 34, y + 60), fill=c + (150,))
glowl = glowl.filter(ImageFilter.GaussianBlur(22))
base.alpha_composite(glowl); base.alpha_composite(gar)
bd = ImageDraw.Draw(base)
for k, (x, y) in enumerate(lights):
    c = lc[k % 4]
    bd.rectangle((x - 6, y + 2, x + 6, y + 14), fill=(40, 36, 30, 255))
    bd.ellipse((x - 12, y + 10, x + 12, y + 44), fill=c + (255,))
    bd.ellipse((x - 5, y + 16, x + 2, y + 26), fill=(255, 255, 255, 170))

# техника
items = [("2026/07/AEROGRIL_2_chashi_do_5MB-1-.png", 500, 800), ("2026/10/CremaX-dlya-sai-ta.png", 520, 1215), ("2026/09/Caffio-Professional-1.7-nobg.png", 500, 1640)]
FLOOR = 790
for path, h, cx in items:
    im = trim(load(path)); s = h / im.size[1]; im = im.resize((int(im.size[0] * s), h), Image.LANCZOS)
    x = cx - im.size[0] // 2; y = FLOOR - h
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((x - 10, FLOOR - 26, x + im.size[0] + 10, FLOOR + 26), fill=(0, 0, 0, 150))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    base.alpha_composite(im, (x, y))

# подарки
def gift(cx, w, h, body, ribbon):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0 = cx - w // 2, FLOOR - h
    d.ellipse((x0 - 8, FLOOR - 16, x0 + w + 8, FLOOR + 16), fill=(0, 0, 0, 120))
    lay = lay.filter(ImageFilter.GaussianBlur(10)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0, y0 + 22, x0 + w, FLOOR), radius=6, fill=body)
    dark = tuple(int(c * 0.8) for c in body[:3]) + (255,)
    d.rectangle((x0 + w * 0.62, y0 + 22, x0 + w, FLOOR), fill=dark)
    d.rounded_rectangle((x0 - 10, y0, x0 + w + 10, y0 + 34), radius=6, fill=tuple(min(255, int(c * 1.08)) for c in body[:3]) + (255,))
    rw = max(10, w // 9)
    d.rectangle((cx - rw // 2, y0, cx + rw // 2, FLOOR), fill=ribbon)
    d.rectangle((x0 - 10, y0 + 40, x0 + w + 10, y0 + 40 + rw), fill=ribbon) if h > 140 else None
    bw = w * 0.32
    d.ellipse((cx - bw, y0 - bw * 0.55, cx, y0 + 6), outline=ribbon, width=rw // 2 + 4)
    d.ellipse((cx, y0 - bw * 0.55, cx + bw, y0 + 6), outline=ribbon, width=rw // 2 + 4)
    d.ellipse((cx - rw * 0.7, y0 - rw * 0.6, cx + rw * 0.7, y0 + rw * 0.6), fill=ribbon)
    base.alpha_composite(lay)
gift(500, 190, 165, (166, 61, 47, 255), (230, 196, 120, 255))
gift(640, 120, 105, (241, 233, 216, 255), (166, 61, 47, 255))
gift(1900, 165, 190, (46, 74, 54, 255), (230, 196, 120, 255))
gift(2040, 115, 115, (200, 161, 90, 255), (166, 61, 47, 255))

# снег
snow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(snow)
for _ in range(420):
    x = random.randint(0, W); y = random.randint(0, H); r = random.choice([2, 2, 3, 3, 4, 5])
    sd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, random.randint(70, 170)))
base.alpha_composite(snow.filter(ImageFilter.GaussianBlur(0.8)))
out = base.convert("RGB")
out.save("ny_cover.jpg", quality=86, optimize=True, progressive=True)
# как обрежет витрина: шапка ПК ~3.45:1, телефон ~1.1:1, карточка блога ~2.2:1
def crop(r, name):
    w, h = (W, int(W / r)) if W / H < r else (int(H * r), H)
    x = (W - w) // 2; y = (H - h) // 2; out.crop((x, y, x + w, y + h)).resize((int(600 * min(r, 2.4) / 2.4 * 2.4), int(600 / max(r, 1) * 1)) if False else (int(w / 3), int(h / 3))).save(f"crop_{name}.jpg", quality=80)
crop(3.45, "desktop"); crop(1.1, "mobile"); crop(2.2, "card")
print("ok", out.size)
