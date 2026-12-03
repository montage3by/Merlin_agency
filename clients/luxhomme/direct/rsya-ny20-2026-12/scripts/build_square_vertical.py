"""Креативы NEWYEAR20 1:1 (1080×1080) и 3:4 (1080×1440) из исправных 16:9 (03.12.2026).
У исходных 1:1 и 3:4 были растянуты крайние пиксели фото и метка «НОВОГОДНЯЯ КОЛЛЕКЦИЯ» налезала на заголовок.
Здесь: логотип и фото берутся из 16:9, текст набран тем же шрифтом (DejaVu Sans Bold), по бокам фото размытый затемнённый фон.
usage: python3 -I build_square_vertical.py   ->  ../creatives/*_1080x1080_v2.jpg, *_1080x1440_v2.jpg, preview_v2.jpg"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CR = os.path.join(HERE, "..", "creatives")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG, GOLD, CREAM, PILL, FOOT = (41, 44, 27), (240, 221, 153), (255, 248, 227), (244, 231, 186), (205, 204, 190)
TEXT = {"airgrill": ("Аэрогриль", "AirChef Dual Pro", True), "coffee": ("Кофемашина", "CremaX", True),
        "general": ("Новогодние", "подарки", False), "mop": ("Паровая швабра", "SC-100 Max", True), "vacuum": ("Пылесос", "Aerlyn", True)}


def photo_area(src, w, h):
    """Фото товара из правой части 16:9 (x 800–1600, левее заходит текст заголовка) по высоте области, бока: размытое затемнённое продолжение."""
    region = src.crop((800, 0, 1600, 900))
    side = h
    sw = int(side * region.width / region.height)
    sharp = region.resize((sw, side), Image.LANCZOS)
    cover = region.resize((max(w, h), int(max(w, h) * region.height / region.width)), Image.LANCZOS)
    cover = cover.crop(((cover.width - w) // 2, (cover.height - h) // 2, (cover.width - w) // 2 + w, (cover.height - h) // 2 + h))
    cover = cover.filter(ImageFilter.GaussianBlur(28))
    cover = Image.blend(cover, Image.new("RGB", (w, h), BG), 0.55)
    mask = Image.new("L", (sw, side), 255)
    d = ImageDraw.Draw(mask)
    fade = 70
    for i in range(fade):  # мягкие левый и правый края
        a = int(255 * i / fade)
        d.line([(i, 0), (i, side)], fill=a)
        d.line([(sw - 1 - i, 0), (sw - 1 - i, side)], fill=a)
    area = cover.copy()
    area.paste(sharp, ((w - sw) // 2, 0), mask)
    top = Image.new("L", (w, h), 255)  # плавный переход от фона к фото сверху
    dt = ImageDraw.Draw(top)
    for i in range(90):
        dt.line([(0, i), (w, i)], fill=int(255 * i / 90))
    out = Image.new("RGB", (w, h), BG)
    out.paste(area, (0, 0), top)
    return out


def build(key, W, H, scale, photo_h):
    src = Image.open(os.path.join(CR, f"{key}_1600x900.jpg")).convert("RGB")
    t1, t2, label = TEXT[key]
    im = Image.new("RGB", (W, H), BG)
    im.paste(photo_area(src, W, photo_h), (0, H - photo_h))
    d = ImageDraw.Draw(im)
    m = int(64 * scale)
    logo = src.crop((96, 76, 326, 120))
    logo = logo.resize((int(logo.width * 1.25 * scale), int(logo.height * 1.25 * scale)), Image.LANCZOS)
    im.paste(logo, (m - 6, int(52 * scale)))
    y = int(52 * scale) + logo.height + int(28 * scale)
    if label:
        f = ImageFont.truetype(FB, int(22 * scale))
        d.text((m, y), "НОВОГОДНЯЯ КОЛЛЕКЦИЯ", font=f, fill=GOLD)
        y += int(46 * scale)
    fh = ImageFont.truetype(FB, int(66 * scale))
    for line in (t1, t2):
        d.text((m, y), line, font=fh, fill=CREAM)
        y += int(80 * scale)
    y += int(8 * scale)
    fs = ImageFont.truetype(FB, int(40 * scale))
    d.text((m, y), "−20% на весь заказ", font=fs, fill=GOLD)
    y += int(70 * scale)
    fp = ImageFont.truetype(FB, int(36 * scale))
    tw = d.textlength("NEWYEAR20", font=fp)
    ph = int(68 * scale)
    d.rounded_rectangle((m, y, m + tw + int(56 * scale), y + ph), radius=int(14 * scale), fill=PILL)
    d.text((m + int(28 * scale), y + ph // 2), "NEWYEAR20", font=fp, fill=BG, anchor="lm")
    y += ph + int(16 * scale)
    d.text((m, y), "Промокод на luxhomme.store", font=ImageFont.truetype(FR, int(24 * scale)), fill=FOOT)
    return im, y + int(24 * scale)


sheet = Image.new("RGB", (5 * 360, 360 + 480), "white")
for i, key in enumerate(TEXT):
    sq, bottom = build(key, 1080, 1080, 1.0, 1080 - 560)
    assert bottom < 1080 - 520 + 40, (key, bottom)
    sq.save(os.path.join(CR, f"{key}_1080x1080_v2.jpg"), quality=92)
    vt, bottom = build(key, 1080, 1440, 1.12, 1440 - 640)
    vt.save(os.path.join(CR, f"{key}_1080x1440_v2.jpg"), quality=92)
    sheet.paste(sq.resize((360, 360)), (i * 360, 0))
    sheet.paste(vt.resize((360, 480)), (i * 360, 360))
sheet.save(os.path.join(CR, "preview_v2.jpg"), quality=85)
print("ok")
