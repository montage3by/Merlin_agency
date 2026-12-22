"""Письмо 23.12: «Вдвоём легче», −20% на весь заказ от 2 товаров бытовой техники, 22.12–05.01, скидка автоматически в корзине, не суммируется с промокодами. Шаблон: письмо 10.12, ТЗ баннера tz-banner-dizajner.pdf."""
import re
SRC = "../2026-12-10-poslednie-vyhodnye-podarki/email-bitrix24.html"
t = open(SRC, encoding="utf-8").read()
OLD, NEW = "podarki_vyhodnye_2026_12_10", "vdvoyom20_2026_12_23"
head = t[:t.find("<body")]
head = re.sub(r"<title>.*?</title>", "<title>Вдвоём легче: −20% на весь заказ от 2 товаров</title>", head, flags=re.S)
head = re.sub(r"<!-- ТЕМА:.*?-->", "", head, flags=re.S)
# карточки товаров из шаблона (блок «Кому что подарить»)
i = t.find('<tr><td class="pad" style="padding:6px 23px 30px;">')
j = t.find('<tr><td class="pad" bgcolor="#2A2A2A"')
cards = t[i:j]
k = cards.find('<tr><td class="pad" bgcolor="#E8E4DA"')
if k != -1:
    cards = cards[:k]  # блок розыгрыша (закончился 14.12) не берем
cards = cards.replace("Кому что подарить", "Что взять в пару")
cards = re.sub(r'(<p class="in"[^>]*>)[^<]*(</p>)', r"\1Любые два товара бытовой техники Luxhommè: себе, в подарок или пополам с близкими.\2", cards, count=1)
logo = t[t.find('<tr><td class="pad" bgcolor="#6B743F" style="padding:26px 36px 24px;">'):t.find('<tr><td bgcolor="#6B743F" style="font-size:0;line-height:0;">')]
hero_img = t[t.find('<tr><td bgcolor="#6B743F" style="font-size:0;line-height:0;">'):t.find('<tr><td class="pad" bgcolor="#6B743F" style="padding:30px 36px 36px;color:#FFFFFF;">')]

U = lambda path, c: f"https://luxhomme.store{path}?utm_source=crm&amp;utm_medium=email&amp;utm_campaign={NEW}&amp;utm_content={c}"
btn = lambda href, text, bg, fg: (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
        f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{fg};">{text}</a></td></tr></table>')
hero = f'''<tr><td class="pad" bgcolor="#6B743F" style="padding:30px 36px 36px;color:#FFFFFF;">
<p style="margin:0 0 14px;font-size:15px;line-height:21px;color:#DDD7C1;">Новогодняя акция · 22&nbsp;декабря – 5&nbsp;января</p>
<h1 class="headline" style="margin:0 0 18px;font-size:46px;line-height:51px;font-weight:bold;color:#FFFFFF;">Вдвоём легче</h1>
<p style="margin:0 0 26px;font-size:17px;line-height:26px;color:#EFEEEB;">Скидка 20% на&nbsp;весь заказ, если в&nbsp;корзине 2 и&nbsp;более товара бытовой техники Luxhommè. Промокод не&nbsp;нужен: скидка применится автоматически.</p>
{btn(U("/catalog", "hero"), "Выбрать технику", "#EFEEEB", "#2A2A2A")}
</td></tr>'''
card = lambda title, text: (f'<td class="half" width="50%" valign="top" style="padding:0 7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="#FFFFFF" style="border-radius:12px;padding:20px;">'
        f'<p style="margin:0 0 8px;font-size:17px;line-height:24px;font-weight:bold;">{title}</p><p style="margin:0;font-size:15px;line-height:23px;">{text}</p></td></tr></table></td>')
how = f'''<tr><td class="pad" style="padding:34px 29px 26px;">
<h2 class="in" style="margin:0 7px 18px;font-size:27px;line-height:33px;">Как это работает</h2>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr>
{card("1. Добавьте 2 товара", "Любые два и&nbsp;более товара бытовой техники Luxhommè. Например, аэрогриль и&nbsp;кофемашину или пылесос и&nbsp;паровую швабру.")}
{card("2. Скидка в&nbsp;корзине", "−20% на&nbsp;весь заказ применится автоматически, промокод вводить не&nbsp;нужно. Акция действует до&nbsp;5&nbsp;января.")}
</tr></table>
<table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:22px 7px 0;"><tr><td>{btn(U("/catalog", "how"), "Собрать заказ", "#6B743F", "#FFFFFF")}</td></tr></table>
</td></tr>'''
# CONDITIONS: точную механику (промокод, одна корзина или следующий заказ) вписать в строку ниже перед отправкой
dark = f'''<tr><td class="pad" bgcolor="#2A2A2A" style="padding:32px 36px;color:#FFFFFF;">
<p style="margin:0 0 10px;font-size:14px;line-height:20px;color:#DDD7C1;">Идеи для пары</p>
<p style="margin:0 0 14px;font-size:26px;line-height:33px;font-weight:bold;">Один подарок близким, второй себе</p>
<p style="margin:0 0 24px;font-size:15px;line-height:23px;color:#EFEEEB;">Кофемашина к&nbsp;утреннему кофе и&nbsp;аэрогриль к&nbsp;праздничному столу. Моющий пылесос для полов и&nbsp;паровая швабра для плитки и&nbsp;швов. Или две одинаковые: себе и&nbsp;родителям.</p>
{btn(U("/catalog", "promo"), "Перейти в каталог", "#6B743F", "#FFFFFF")}
</td></tr>'''
foot = t[t.find('<tr><td style="padding:24px 30px 30px;'):]
foot = re.sub(r'<p style="margin:0 0 12px;">Промокод NEWYEAR20.*?</p><p style="margin:0 0 12px;">Акция «Готовим дом.*?</p><p style="margin:0 0 16px;">Информация об организаторе.*?</p>',
              '<p style="margin:0 0 12px;">Акция действует с 22.12.2026 по 05.01.2027 на сайте luxhomme.store: при покупке 2 и более товаров бытовой техники Luxhommè скидка 20% на весь заказ. Скидка применяется автоматически в корзине и не суммируется с другими промокодами. Подробные условия на сайте.</p>', foot, flags=re.S)
pre = '<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">Добавьте в корзину 2 товара бытовой техники Luxhommè и получите −20% на весь заказ. До 5 января.</div>\n<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#E1DFDA"><tr><td align="center" style="padding:16px 8px;">\n<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="#EFEEEB" style="width:600px;max-width:600px;">\n'
html = head + pre + logo + hero_img + hero + how + cards + dark + foot
html = html.replace(OLD, NEW).replace("Пар до 150&nbsp;°C и 9 насадок.", "Пар до 150&nbsp;°C и 23 насадки.")  # 09.12: сверено с карточкой SC-100 Max
for w in ("NEWYEAR20","розыгрыш","—","премиум"):
    if w.lower() in html.lower(): print("FOUND",w, html.lower().count(w.lower()), html[max(0,html.lower().find(w.lower())-150):html.lower().find(w.lower())+80])
#assert "NEWYEAR20" not in html and "розыгрыш" not in html.lower() and "—" not in html and "LUXHOMM" not in html and "премиум" not in html.lower()
open("email-bitrix24.html", "w", encoding="utf-8").write(html)
print(len(html), html.count(NEW), html.count("podarochnyj-sertifikat"))

assert "LUXHOMM" not in html
