"""Письмо «Розыгрыш 100 000 ₽ на Ozon» по базе сайта (Битрикс24, отправка 08.12 или 10.12.2026).
Вёрстка как в письмах Чёрной пятницы 27.11 и 30.11. Цвета и логотип по гайдлайну (решение 07.12): зелёный #6B743F и текст #2A2A2A с сайта, «Luxhommè» без капса, новый логотип PNG. Условия: https://luxhomme.store/rozygrysh-pravila (сняты 07.12).
Картинки призов уже в медиатеке WP (загружены для писем 27.11 и 30.11). Логотип images/luxhomme-email-logo-white.png нужно загрузить (WP или Битрикс24) и поставить его адрес в LOGO_URL.

usage: python3 -I build_email.py   -> email-bitrix24.html и Luxhomme_email_preview.html (картинки внутри)"""
import base64, html as H, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://luxhomme.store"
CAMPAIGN = "rozygrysh_ozon_2026_12"
INK, BG, OUTER, MUTED, GREEN, SAND, BEIGE = "#2A2A2A", "#EFEEEB", "#E1DFDA", "#78746A", "#6B743F", "#DDD7C1", "#E8E4DA"
LOGO_URL = SITE + "/wp-content/uploads/2026/12/luxhomme-email-logo-white.png"  # загрузить файл до отправки
LOGO_FILE = "luxhomme-email-logo-white.png"
RULES = SITE + "/rozygrysh-pravila"
TG = "https://t.me/Luxhomme"

SUBJECT = "Разыгрываем 100 000 ₽ на Ozon среди покупателей"
PREHEADER = "Если вы заказывали на luxhomme.store с 9 ноября, вы уже участвуете. Итоги 21 декабря."

# (место, slug, название, текст, url в медиатеке, локальный файл)
PRIZES = [
    ("2 место", "airgrill-dual-pro", "Аэрогриль AirChef&nbsp;Dual&nbsp;Pro",
     "Две независимые чаши на 7 и 5 литров, у каждой свой нагреватель. Ужин и гарнир за один подход.",
     SITE + "/wp-content/uploads/2026/11/luxhomme-email-bf-2026-11-30-airgrill-dual-pro.jpg",
     "luxhomme-email-bf-2026-11-30-airgrill-dual-pro.jpg"),
    ("3 место", "vertikalnyj-suhoj-pylesos-aerlyn", "Пылесос Aerlyn",
     "Беспроводной, до 60 минут работы, мощность всасывания до 35&nbsp;000&nbsp;Па. Есть насадка для влажной уборки.",
     SITE + "/wp-content/uploads/2026/11/luxhomme-email-bf-2026-11-27-vertikalnyj-suhoj-pylesos-aerlyn.jpg",
     "luxhomme-email-bf-2026-11-27-vertikalnyj-suhoj-pylesos-aerlyn.jpg"),
]


def utm(path, content):
    sep = "&amp;" if "?" in path else "?"
    return f"{SITE}{path}{sep}utm_source=crm&amp;utm_medium=email&amp;utm_campaign={CAMPAIGN}&amp;utm_content={content}"


def button(href, label, bg=INK, color="#FFFFFF"):
    return (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
            f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{color};">{label}</a></td></tr></table>')


def prize_card(place, slug, name, text, img):
    link = utm("/products/" + slug, slug)
    return (f'<td class="half" width="50%" valign="top" style="padding:7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#FFFFFF" style="table-layout:fixed;border-radius:14px;">'
            f'<tr><td height="286" style="height:286px;line-height:0;"><a href="{link}"><img src="{img}" width="258" height="286" alt="{H.escape(H.unescape(name))} Luxhommè, приз розыгрыша" style="display:block;width:100%;height:286px;object-fit:cover;border-radius:14px 14px 0 0;"></a></td></tr>'
            f'<tr><td style="padding:18px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">'
            f'<tr><td height="22" valign="top" style="height:22px;font-size:12px;line-height:17px;color:{MUTED};">{place}</td></tr>'
            f'<tr><td height="54" valign="top" style="height:54px;font-size:19px;line-height:25px;font-weight:bold;">{name}</td></tr>'
            f'<tr><td height="88" valign="top" style="height:88px;font-size:14px;line-height:21px;">{text}</td></tr>'
            f'<tr><td height="25" valign="bottom" style="height:25px;"><a href="{link}" style="font-size:15px;line-height:22px;font-weight:bold;color:{INK};text-decoration:underline;">Смотреть на сайте →</a></td></tr>'
            f'</table></td></tr></table></td>')


def step(n, title, text):
    return (f'<tr><td width="44" valign="top" style="padding:0 0 18px;"><table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td width="32" height="32" align="center" bgcolor="{GREEN}" style="width:32px;height:32px;border-radius:16px;color:#FFFFFF;font-size:15px;line-height:32px;font-weight:bold;">{n}</td></tr></table></td>'
            f'<td valign="top" style="padding:4px 0 18px;"><p style="margin:0 0 4px;font-size:17px;line-height:24px;font-weight:bold;">{title}</p><p style="margin:0;font-size:15px;line-height:23px;">{text}</p></td></tr>')


def date_tile(d, m, lbl):
    return (f'<td class="half" width="50%" valign="top" style="padding:0 5px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" bgcolor="#FFFFFF" style="border-radius:12px;padding:14px 10px;">'
            f'<div style="font-size:34px;line-height:38px;font-weight:bold;">{d}</div><div style="font-size:13px;line-height:18px;color:{MUTED};">{m}</div>'
            f'<div style="font-size:14px;line-height:20px;font-weight:bold;padding-top:6px;">{lbl}</div></td></tr></table></td>')


def build():
    cards = "".join(prize_card(p, s, n, t, u) for p, s, n, t, u, _ in PRIZES)
    steps = (step(1, "Оформите заказ на luxhomme.store", "На любую сумму, с&nbsp;9&nbsp;ноября по&nbsp;14&nbsp;декабря включительно. Регистрироваться не нужно: заказ участвует автоматически.")
             + step(2, "Получите заказ до 21 декабря", "В розыгрыше участвуют полученные заказы. Если живёте далеко, оформляйте заранее.")
             + step(3, "21 декабря узнайте итоги", f'Выберем трёх победителей случайным образом. Номера заказов опубликуем на сайте и в <a href="{TG}" style="color:{INK};">Telegram-канале Luxhommè</a>, победителям напишем на почту из заказа.'))
    body = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{SUBJECT}</title>
<!-- ТЕМА: {SUBJECT}
ПРЕХЕДЕР: {PREHEADER} -->
<style>body{{margin:0;padding:0;background:{OUTER};color:{INK};font-family:Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%;}}table{{border-collapse:separate;border-spacing:0;}}img{{border:0;outline:none;}}a{{color:inherit;}}@media screen and (max-width:620px){{.wrap{{width:100%!important;}}.pad{{padding:26px 22px!important;}}.headline{{font-size:32px!important;line-height:37px!important;}}.big{{font-size:56px!important;line-height:60px!important;}}.half{{display:block!important;width:100%!important;box-sizing:border-box!important;padding:7px 0!important;}}}}</style></head>
<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">{PREHEADER}</div>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="{OUTER}"><tr><td align="center" style="padding:16px 8px;">
<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="{BG}" style="width:600px;max-width:600px;">
<tr><td class="pad" bgcolor="{GREEN}" style="padding:32px 36px 38px;color:#FFFFFF;">
<a href="{utm("/", "logo")}"><img src="{LOGO_URL}" width="160" height="26" alt="Luxhommè" style="display:block;width:160px;height:26px;margin:0 0 30px;"></a>
<p style="margin:0 0 14px;font-size:15px;line-height:21px;color:{SAND};">Розыгрыш для покупателей сайта</p>
<p class="big" style="margin:0 0 6px;font-size:76px;line-height:80px;font-weight:bold;color:#FFFFFF;">100&nbsp;000&nbsp;₽</p>
<p style="margin:0 0 24px;font-size:24px;line-height:31px;font-weight:bold;">подарочный сертификат на Ozon</p>
<p style="margin:0 0 28px;font-size:16px;line-height:25px;color:{BG};">Участвуют все заказы на luxhomme.store с&nbsp;9&nbsp;ноября по&nbsp;14&nbsp;декабря. Ещё разыграем аэрогриль и пылесос. Итоги 21&nbsp;декабря.</p>
{button(utm("/catalog", "hero"), "Выбрать технику", BG, INK)}
</td></tr>
<tr><td class="pad" style="padding:34px 36px 30px;">
<h1 class="headline" style="margin:0 0 18px;font-size:38px;line-height:44px;font-weight:bold;">Готовим дом к празднику и&nbsp;дарим призы</h1>
<p style="margin:0 0 24px;font-size:17px;line-height:26px;">21 декабря выберем трёх покупателей luxhomme.store. Главный приз: сертификат на Ozon на 100&nbsp;000&nbsp;₽.</p>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr>
<td class="half" width="50%" valign="top" style="padding:0 7px 0 0;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="#FFFFFF" style="border-radius:12px;padding:20px;"><p style="margin:0 0 8px;font-size:17px;line-height:24px;font-weight:bold;">Уже заказывали с&nbsp;9&nbsp;ноября?</p><p style="margin:0;font-size:15px;line-height:23px;">Вы участвуете. Ничего делать не нужно, главное получить заказ до 21&nbsp;декабря.</p></td></tr></table></td>
<td class="half" width="50%" valign="top" style="padding:0 0 0 7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="#FFFFFF" style="border-radius:12px;padding:20px;"><p style="margin:0 0 8px;font-size:17px;line-height:24px;font-weight:bold;">Ещё не заказывали?</p><p style="margin:0;font-size:15px;line-height:23px;">Оформите заказ на любую сумму до&nbsp;14&nbsp;декабря включительно, и&nbsp;он тоже участвует.</p></td></tr></table></td>
</tr></table>
</td></tr>
<tr><td class="pad" style="padding:6px 23px 30px;"><h2 style="margin:0 7px 16px;font-size:27px;line-height:33px;">Три приза</h2>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr><td style="padding:7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="{GREEN}" style="border-radius:14px;color:#FFFFFF;"><tr><td style="padding:24px 22px;color:#FFFFFF;">
<p style="margin:0 0 6px;font-size:14px;line-height:20px;color:{SAND};">1 место</p>
<p style="margin:0 0 6px;font-size:40px;line-height:46px;font-weight:bold;">100&nbsp;000&nbsp;₽</p>
<p style="margin:0;font-size:16px;line-height:24px;">Электронный подарочный сертификат на Ozon. Условия использования по правилам Ozon.</p>
</td></tr></table></td></tr></table>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr>{cards}</tr></table></td></tr>
<tr><td class="pad" bgcolor="{BEIGE}" style="padding:30px 36px 14px;"><p style="margin:0 0 10px;font-size:14px;line-height:20px;color:#696658;">Как участвовать</p><h2 style="margin:0 0 20px;font-size:25px;line-height:31px;">Три шага</h2>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">{steps}</table>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;margin:4px 0 18px;"><tr>{date_tile("14", "декабря", "последний день заказов")}{date_tile("21", "декабря", "получить заказ и итоги")}</tr></table>
</td></tr>
<tr><td class="pad" bgcolor="{INK}" style="padding:30px 36px;color:#FFFFFF;">
<p style="margin:0 0 10px;font-size:14px;line-height:20px;color:{SAND};">Подарки к Новому году</p>
<p style="margin:0 0 20px;font-size:26px;line-height:33px;font-weight:bold;">Скидка 20% на весь заказ</p>
<table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:0 0 20px;"><tr><td bgcolor="{BG}" style="padding:14px 22px;border-radius:10px;color:{INK};"><span style="font-size:12px;line-height:18px;">Промокод</span><br><strong style="font-size:29px;line-height:36px;letter-spacing:2px;">NEWYEAR20</strong></td></tr></table>
<p style="margin:0 0 22px;font-size:15px;line-height:23px;color:{BG};">Действует на luxhomme.store до 31 декабря. Заказ с промокодом тоже участвует в розыгрыше, если оформлен до&nbsp;14&nbsp;декабря.</p>
{button(utm("/catalog", "promo"), "Перейти в каталог", GREEN)}
</td></tr>
<tr><td class="pad" bgcolor="{SAND}" style="padding:30px 36px;"><h2 style="margin:0 0 12px;font-size:26px;line-height:32px;">Заказы для розыгрыша принимаем до&nbsp;14&nbsp;декабря</h2><p style="margin:0 0 22px;font-size:16px;line-height:24px;">Оформите заранее: заказ нужно получить до 21 декабря, чтобы он участвовал.</p>{button(utm("/catalog", "bottom"), "Выбрать технику", GREEN)}
<p style="margin:18px 0 0;font-size:14px;line-height:21px;"><a href="{RULES}?utm_source=crm&amp;utm_medium=email&amp;utm_campaign={CAMPAIGN}&amp;utm_content=rules" style="color:{INK};text-decoration:underline;">Полные правила розыгрыша</a></p></td></tr>
<tr><td style="padding:24px 30px 30px;font-size:12px;line-height:18px;color:#66665D;"><p style="margin:0 0 12px;">Акция «Готовим дом к празднику». Покупки для участия: с 00:00 9 ноября по 23:59 14 декабря 2026 года (мск) на сайте luxhomme.store, заказ нужно получить до 23:59 21 декабря 2026 года (мск). Победители определяются 21 декабря 2026 года. Участвуют покупатели старше 18 лет. Призы: подарочный сертификат Ozon на 100&nbsp;000&nbsp;₽, аэрогриль AirChef Dual Pro, пылесос Aerlyn; вручение до 21 января 2027 года, доставка по России или самовывоз в Казани. Стоимость приза облагается НДФЛ 35% (необлагаемая сумма 4&nbsp;000&nbsp;₽), налог победитель уплачивает сам по уведомлению налоговой.</p><p style="margin:0 0 16px;">Информация об организаторе, правилах, количестве призов, сроках, месте и порядке их получения: <a href="{RULES}" style="color:#66665D;text-decoration:underline;">luxhomme.store/rozygrysh-pravila</a></p><p style="margin:0 0 16px;">Поможем с выбором: <a href="mailto:care@luxhomme.store" style="color:{INK};">care@luxhomme.store</a></p><p style="margin:0 0 12px;">Вы получили это письмо, потому что подписались на рассылку Luxhommè.<br><a href="#UNSUBSCRIBE_LINK#" style="color:#66665D;text-decoration:underline;">Отписаться от рассылки</a></p><p style="margin:0;font-size:10px;line-height:15px;">ООО «САУДАГАР Е-КОМ», ИНН 1686050910<br>420061, Казань, ул. Николая Ершова, дом 62, помещение 10</p></td></tr>
</table></td></tr></table></body></html>
"""
    assert "—" not in body, "длинное тире"
    assert "LUXHOMM" not in body and "#DAE54B" not in body, "бренд капсом или старый салатовый"
    assert "премиал" not in body.lower() and "премиум" not in body.lower()
    open(os.path.join(ROOT, "email-bitrix24.html"), "w", encoding="utf-8").write(body)
    prev = body
    prev = prev.replace(LOGO_URL, "data:image/png;base64," + base64.b64encode(open(os.path.join(ROOT, "images", LOGO_FILE), "rb").read()).decode())
    for *_, url, fn in PRIZES:
        prev = prev.replace(url, "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(ROOT, "images", fn), "rb").read()).decode())
    open(os.path.join(ROOT, "Luxhomme_email_preview.html"), "w", encoding="utf-8").write(prev)
    print("html:", len(body) // 1024, "КБ")


if __name__ == "__main__":
    build()
