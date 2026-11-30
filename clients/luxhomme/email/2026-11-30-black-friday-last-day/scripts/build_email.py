"""Письмо «Последний день Чёрной пятницы» (Битрикс24, 30.11.2026). Шаблон: письмо 27.11 (`../../2026-11-27-black-friday/`).

usage:
  python3 -I build_email.py images   # скачать фото, сжать под письмо, загрузить в медиатеку WP -> images.json
  python3 -I build_email.py build    # цены из каталога сайта -> email-bitrix24.html и превью с картинками внутри
Перед отправкой запустить build ещё раз: цены на сайте меняются почти каждый день.
Авторизацию в WP подставляет прокси окружения Merlin_agency."""
import base64, html as H, io, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://luxhomme.store"
UP = SITE + "/wp-content/uploads/"
CAMPAIGN = "bf_last_day_2026_11_30"
INK, BG, OUTER, MUTED, LIME, BEIGE = "#161616", "#EFEEEB", "#E1DFDA", "#78746A", "#DAE54B", "#E8E4DA"

SUBJECT = "Сегодня последний день Чёрной пятницы"
PREHEADER = "Промокод BLACK20: −20% на весь заказ. Завтра код уже не сработает."

# slug: (подпись, название, текст, исходное фото)
PRODUCTS = [
    ("airgrill-dual-pro", "Ужин и гарнир за один подход", "Аэрогриль AirChef Dual Pro",
     "Две независимые чаши на 7 и 5 литров, у каждой свой нагреватель. 18 программ, корочка почти без масла.", "2026/07/aerogril-14-1.png"),
    ("cremax", "Кофе как в кофейне", "Кофемашина CremaX",
     "Встроенная кофемолка с 20 степенями помола, помпа 20 бар, два капучинатора и 10 программ.", "2026/10/CremaX-1.1.jpg"),
    ("sc-100", "Уборка паром без химии", "Паровая швабра SC-100 Max",
     "Моет ламинат, паркет, линолеум и кварцвинил. Справляется с окнами и кухней, пар меняется под насадку.", "2025/09/VMP-stranitsa-tovara-29.png"),
    ("vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg", "Тренировки дома", "Виброплатформа 3D с EMS",
     "3D-вибрация, EMS и прогрев. Нагрузка до 150 кг, управление с пульта и Bluetooth-браслета.",
     "2026/07/hf_20260601_122621_948b5ac2_1879_4fd6_b191_3dfe3add6664_1_1.png"),
]
HERO_SRC = os.path.join(ROOT, "..", "..", "direct", "creatives-bf-2026-11", "aerogrili_1080.jpg")
HERO_ALT = "Последний день Чёрной пятницы в Luxhommè: −20% на весь заказ по промокоду BLACK20"


def utm(path, content):
    sep = "&amp;" if "?" in path else "?"
    return f"{SITE}{path}{sep}utm_source=crm&amp;utm_medium=email&amp;utm_campaign={CAMPAIGN}&amp;utm_content={content}"


def rub(n):
    return f"{n:,}".replace(",", "&nbsp;") + "&nbsp;₽"


def get(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def images():
    from PIL import Image, ImageOps
    os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
    out = {}
    jobs = [("hero", open(HERO_SRC, "rb").read(), (1200, 1200), HERO_ALT)] + \
           [(s, get(UP + src), (560, 620), name) for s, _, name, _, src in PRODUCTS]
    for key, raw, size, alt in jobs:
        im = Image.open(io.BytesIO(raw))
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
        im = ImageOps.fit(im.convert("RGB"), size, Image.LANCZOS, centering=(0.5, 0.45))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=82, optimize=True, progressive=True)
        short = "vibroplatforma-3d" if key.startswith("vibroplatforma") else key
        fn = f"luxhomme-email-bf-2026-11-30-{short}.jpg"
        open(os.path.join(ROOT, "images", fn), "wb").write(buf.getvalue())
        req = urllib.request.Request(SITE + "/wp-json/wp/v2/media", method="POST", data=buf.getvalue(),
                                     headers={"Content-Type": "image/jpeg", "Content-Disposition": f'attachment; filename="{fn}"'})
        m = json.load(urllib.request.urlopen(req, timeout=120))
        req = urllib.request.Request(f"{SITE}/wp-json/wp/v2/media/{m['id']}", method="POST",
                                     data=json.dumps({"alt_text": alt}).encode(), headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=60).read()
        out[key] = {"id": m["id"], "url": m["source_url"], "file": fn, "kb": len(buf.getvalue()) // 1024}
        print(key, out[key])
    json.dump(out, open(os.path.join(HERE, "images.json"), "w"), indent=1)


def card(slug, kicker, name, text, img, price, regular):
    disp = name.replace("AirChef Dual Pro", "AirChef&nbsp;Dual&nbsp;Pro").replace("SC-100 Max", "SC&#8209;100&nbsp;Max").replace("3D с EMS", "3D с&nbsp;EMS")
    old =f'<span style="font-size:15px;line-height:22px;color:{MUTED};text-decoration:line-through;font-weight:normal;">{rub(regular)}</span>' if regular > price else ""
    return (f'<td class="half" width="50%" valign="top" style="padding:7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#FFFFFF" style="table-layout:fixed;border-radius:14px;">'
            f'<tr><td height="286" style="height:286px;line-height:0;"><a href="{utm("/products/" + slug, slug)}"><img src="{img}" width="258" height="286" alt="{H.escape(name)} Luxhommè" style="display:block;width:100%;height:286px;object-fit:cover;border-radius:14px 14px 0 0;"></a></td></tr>'
            f'<tr><td style="padding:18px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">'
            f'<tr><td height="22" valign="top" style="height:22px;font-size:12px;line-height:17px;color:{MUTED};">{kicker}</td></tr>'
            f'<tr><td height="54" valign="top" style="height:54px;font-size:19px;line-height:25px;font-weight:bold;">{disp}</td></tr>'
            f'<tr><td height="32" valign="top" style="height:32px;font-size:21px;line-height:28px;font-weight:bold;">{rub(price)} {old}</td></tr>'
            f'<tr><td height="92" valign="top" style="height:92px;font-size:14px;line-height:21px;">{text}</td></tr>'
            f'<tr><td height="25" valign="bottom" style="height:25px;"><a href="{utm("/products/" + slug, slug)}" style="font-size:15px;line-height:22px;font-weight:bold;color:{INK};text-decoration:underline;">Смотреть на сайте →</a></td></tr>'
            f'</table></td></tr></table></td>')


def button(href, label, bg=INK, color="#FFFFFF"):
    return (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
            f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{color};">{label}</a></td></tr></table>')


def build():
    imgs = json.load(open(os.path.join(HERE, "images.json")))
    cat = {r["slug"]: r for r in json.loads(get(SITE + "/wp-json/wc/store/v1/products?per_page=100"))}
    def pr(slug):
        p = cat[slug]["prices"]; k = 10 ** p["currency_minor_unit"]
        assert cat[slug]["is_in_stock"], f"{slug} нет в наличии"
        return int(p["price"]) // k, int(p["regular_price"]) // k
    cards = [card(s, kk, n, t, imgs[s]["url"], *pr(s)) for s, kk, n, t, _ in PRODUCTS]
    rows = f"<tr>{cards[0]}{cards[1]}</tr><tr>{cards[2]}{cards[3]}</tr>"
    def day(d, lbl, today):
        bg, fg, deco = (LIME, INK, "none") if today else ("#2C2C2C", "#8C8A84", "line-through")
        return (f'<td width="25%" align="center" style="padding:0 4px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" bgcolor="{bg}" style="border-radius:10px;padding:10px 0;color:{fg};">'
                f'<div style="font-size:26px;line-height:30px;font-weight:bold;text-decoration:{deco};">{d}</div><div style="font-size:11px;line-height:15px;">{lbl}</div></td></tr></table></td>')
    days = day("27", "главный день", False) + day("28", "суббота", False) + day("29", "День матери", False) + day("30", "сегодня", True)
    body = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{SUBJECT}</title>
<!-- ТЕМА: {SUBJECT}
ПРЕХЕДЕР: {PREHEADER} -->
<style>body{{margin:0;padding:0;background:{OUTER};color:{INK};font-family:Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%;}}table{{border-collapse:separate;border-spacing:0;}}img{{border:0;outline:none;}}a{{color:inherit;}}@media screen and (max-width:620px){{.wrap{{width:100%!important;}}.pad{{padding:26px 22px!important;}}.headline{{font-size:34px!important;line-height:39px!important;}}.half{{display:block!important;width:100%!important;box-sizing:border-box!important;padding:7px 0!important;}}}}</style></head>
<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">{PREHEADER}</div>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="{OUTER}"><tr><td align="center" style="padding:16px 8px;">
<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="{BG}" style="width:600px;max-width:600px;">
<tr><td style="padding:0;font-size:0;line-height:0;"><a href="{utm("/catalog", "hero")}"><img src="{imgs["hero"]["url"]}" width="600" alt="{H.escape(HERO_ALT)}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></a></td></tr>
<tr><td class="pad" style="padding:34px 36px 32px;">
<p style="margin:0 0 22px;font-size:12px;line-height:18px;letter-spacing:2px;color:#696658;">30 НОЯБРЯ · ПОСЛЕДНИЙ ДЕНЬ ЧЁРНОЙ ПЯТНИЦЫ</p>
<h1 class="headline" style="margin:0 0 22px;font-size:42px;line-height:47px;font-weight:bold;">BLACK20 работает<br>до конца дня</h1>
<p style="margin:0 0 16px;font-size:17px;line-height:26px;">Чёрная пятница в Luxhommè заканчивается сегодня. По промокоду BLACK20 скидка 20% на весь заказ на сайте. Завтра код уже не сработает.</p>
<p style="margin:0 0 24px;font-size:17px;line-height:26px;">Если товар ждёт в корзине или вы откладывали покупку на конец акции, сейчас самое время оформить заказ.</p>
{button(utm("/catalog", "intro"), "Выбрать технику")}
</td></tr>
<tr><td class="pad" bgcolor="{INK}" style="padding:30px 36px;color:#FFFFFF;">
<p style="margin:0 0 10px;font-size:13px;line-height:20px;letter-spacing:1px;color:{LIME};">ЧЁРНАЯ ПЯТНИЦА · ПОСЛЕДНИЙ ДЕНЬ</p>
<p style="margin:0 0 20px;font-size:26px;line-height:33px;font-weight:bold;">Остался один день</p>
<table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:0 0 22px;"><tr><td bgcolor="{BG}" style="padding:14px 22px;border-radius:10px;color:{INK};"><span style="font-size:12px;line-height:18px;">Ваш промокод</span><br><strong style="font-size:29px;line-height:36px;letter-spacing:2px;">BLACK20</strong></td></tr></table>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;margin:0 0 20px;"><tr>{days}</tr></table>
<p style="margin:0;font-size:15px;line-height:23px;color:{BG};">Скидка 20% на весь заказ. Введите код при оформлении заказа на luxhomme.store до конца дня 30 ноября.</p>
</td></tr>
<tr><td class="pad" style="padding:30px 23px;"><h2 style="margin:0 7px 10px;font-size:27px;line-height:33px;">Успейте забрать по цене Чёрной пятницы</h2><p style="margin:0 7px 18px;font-size:16px;line-height:24px;">Кухня, кофе, уборка и тренировки дома. Цены на сайте на 30 ноября.</p>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">{rows}</table></td></tr>
<tr><td class="pad" bgcolor="{BEIGE}" style="padding:28px 36px;"><p style="margin:0 0 10px;font-size:12px;line-height:18px;letter-spacing:2px;color:#696658;">ПОДАРКИ К НОВОМУ ГОДУ</p><h2 style="margin:0 0 14px;font-size:25px;line-height:31px;">Купите подарки сегодня</h2><p style="margin:0 0 18px;font-size:16px;line-height:25px;">Если собирались дарить технику на Новый год, по BLACK20 сегодня это на 20% дешевле. Подарок спокойно дождётся праздника, а в декабре останется время на всё остальное.</p>
<a href="{utm("/catalog", "new_year")}" style="font-size:16px;line-height:22px;font-weight:bold;color:{INK};text-decoration:underline;">Выбрать подарок →</a></td></tr>
<tr><td class="pad" bgcolor="{LIME}" style="padding:30px 36px;"><h2 style="margin:0 0 12px;font-size:26px;line-height:32px;">Завтра BLACK20 уже не сработает</h2><p style="margin:0 0 22px;font-size:16px;line-height:24px;">Скидка 20% на весь заказ на luxhomme.store действует до конца дня 30 ноября.</p>{button(utm("/catalog", "bottom"), "Перейти в каталог")}</td></tr>
<tr><td style="padding:24px 30px 30px;font-size:12px;line-height:18px;color:#66665D;"><p style="margin:0 0 16px;">BLACK20 действует только при заказе на luxhomme.store до 30.11.2026 включительно. Примените промокод при оформлении заказа. Цены указаны на 30.11.2026 и могут измениться. Срок доставки в ваш город уточняйте перед покупкой.</p><p style="margin:0 0 16px;">Поможем с выбором: <a href="mailto:care@luxhomme.store" style="color:{INK};">care@luxhomme.store</a></p><p style="margin:0 0 12px;">Вы получили это письмо, потому что подписались на рассылку Luxhommè.<br><a href="#UNSUBSCRIBE_LINK#" style="color:#66665D;text-decoration:underline;">Отписаться от рассылки</a></p><p style="margin:0;font-size:10px;line-height:15px;">ООО «САУДАГАР Е-КОМ», ИНН 1686050910<br>420061, Казань, ул. Николая Ершова, дом 62, помещение 10</p></td></tr>
</table></td></tr></table></body></html>
"""
    assert "—" not in body, "длинное тире"
    assert "премиал" not in body.lower() and "премиум" not in body.lower()
    open(os.path.join(ROOT, "email-bitrix24.html"), "w", encoding="utf-8").write(body)
    prev = body
    for v in imgs.values():
        local = os.path.join(ROOT, "images", v["file"])
        prev = prev.replace(v["url"], "data:image/jpeg;base64," + base64.b64encode(open(local, "rb").read()).decode())
    open(os.path.join(ROOT, "Luxhomme_email_preview.html"), "w", encoding="utf-8").write(prev)
    print("цены:", {s: pr(s) for s, *_ in PRODUCTS})
    print("html:", len(body) // 1024, "КБ; картинки:", sum(v["kb"] for v in imgs.values()), "КБ")


if __name__ == "__main__":
    {"images": images, "build": build}[sys.argv[1]]()
