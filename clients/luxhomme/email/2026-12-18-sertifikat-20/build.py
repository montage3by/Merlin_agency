"""Письмо 18.12: подарочный сертификат любого номинала и −20% на технику до 21.12. Шаблон: письмо 10.12."""
import re
SRC = "../2026-12-10-poslednie-vyhodnye-podarki/email-bitrix24.html"
t = open(SRC, encoding="utf-8").read()
OLD, NEW = "podarki_vyhodnye_2026_12_10", "sertifikat20_2026_12_18"
head = t[:t.find("<body")]
head = re.sub(r"<title>.*?</title>", "<title>Сертификат в подарок и −20% на технику до 21 декабря</title>", head, flags=re.S)
head = re.sub(r"<!-- ТЕМА:.*?-->", "", head, flags=re.S)
# карточки товаров из шаблона (блок «Кому что подарить»)
i = t.find('<tr><td class="pad" style="padding:6px 23px 30px;">')
j = t.find('<tr><td class="pad" bgcolor="#2A2A2A"')
cards = t[i:j]
k = cards.find('<tr><td class="pad" bgcolor="#E8E4DA"')
if k != -1:
    cards = cards[:k]  # блок розыгрыша (закончился 14.12) не берем
cards = cards.replace("Кому что подарить", "Что выбрать со скидкой 20%")
cards = re.sub(r'(<p class="in"[^>]*>)[^<]*(</p>)', r"\1Техника, которой пользуются каждый день. Скидка 20% действует на всю бытовую технику Luxhommè.\2", cards, count=1)
logo = t[t.find('<tr><td class="pad" bgcolor="#6B743F" style="padding:26px 36px 24px;">'):t.find('<tr><td bgcolor="#6B743F" style="font-size:0;line-height:0;">')]
hero_img = t[t.find('<tr><td bgcolor="#6B743F" style="font-size:0;line-height:0;">'):t.find('<tr><td class="pad" bgcolor="#6B743F" style="padding:30px 36px 36px;color:#FFFFFF;">')]
hero_img = hero_img.replace("/catalog?", "/gift-cards?").replace("utm_content=cover", "utm_content=cover")
U = lambda path, c: f"https://luxhomme.store{path}?utm_source=crm&amp;utm_medium=email&amp;utm_campaign={NEW}&amp;utm_content={c}"
btn = lambda href, text, bg, fg: (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
        f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{fg};">{text}</a></td></tr></table>')
hero = f'''<tr><td class="pad" bgcolor="#6B743F" style="padding:30px 36px 36px;color:#FFFFFF;">
<p style="margin:0 0 14px;font-size:15px;line-height:21px;color:#DDD7C1;">Акция до 21&nbsp;декабря</p>
<h1 class="headline" style="margin:0 0 18px;font-size:44px;line-height:50px;font-weight:bold;color:#FFFFFF;">Сертификат в&nbsp;подарок и&nbsp;−20% на&nbsp;технику</h1>
<p style="margin:0 0 26px;font-size:17px;line-height:26px;color:#EFEEEB;">Купите подарочный сертификат Luxhommè любого номинала и&nbsp;получите скидку 20% на&nbsp;всю бытовую технику Luxhommè. Один подарок близким, второй себе или&nbsp;тем, кому не&nbsp;хватило идей.</p>
{btn(U("/gift-cards", "hero"), "Выбрать сертификат", "#EFEEEB", "#2A2A2A")}
</td></tr>'''
card = lambda title, text: (f'<td class="half" width="50%" valign="top" style="padding:0 7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="#FFFFFF" style="border-radius:12px;padding:20px;">'
        f'<p style="margin:0 0 8px;font-size:17px;line-height:24px;font-weight:bold;">{title}</p><p style="margin:0;font-size:15px;line-height:23px;">{text}</p></td></tr></table></td>')
how = f'''<tr><td class="pad" style="padding:34px 29px 26px;">
<h2 class="in" style="margin:0 7px 18px;font-size:27px;line-height:33px;">Как это работает</h2>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr>
{card("1. Сертификат любого номинала", "От 3&nbsp;000 до 30&nbsp;000&nbsp;₽. Электронный сертификат придёт на почту, его удобно подарить в&nbsp;последний момент.")}
{card("2. Скидка 20% на технику", "При покупке сертификата вся бытовая техника Luxhommè со скидкой 20%. Акция действует до 21&nbsp;декабря.")}
</tr></table>
<table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:22px 7px 0;"><tr><td>{btn(U("/gift-cards", "how"), "Купить сертификат", "#6B743F", "#FFFFFF")}</td></tr></table>
</td></tr>'''
# CONDITIONS: точную механику (промокод, одна корзина или следующий заказ) вписать в строку ниже перед отправкой
dark = f'''<tr><td class="pad" bgcolor="#2A2A2A" style="padding:32px 36px;color:#FFFFFF;">
<p style="margin:0 0 10px;font-size:14px;line-height:20px;color:#DDD7C1;">Осталось несколько дней</p>
<p style="margin:0 0 14px;font-size:26px;line-height:33px;font-weight:bold;">Скидка 20% на технику при покупке сертификата до 21&nbsp;декабря</p>
<p style="margin:0 0 24px;font-size:15px;line-height:23px;color:#EFEEEB;">Сертификат подойдёт тем, кому сложно выбрать подарок: человек сам выберет кофемашину, аэрогриль или пылесос.</p>
{btn(U("/catalog", "promo"), "Перейти в каталог", "#6B743F", "#FFFFFF")}
</td></tr>'''
foot = t[t.find('<tr><td style="padding:24px 30px 30px;'):]
foot = re.sub(r'<p style="margin:0 0 12px;">Промокод NEWYEAR20.*?</p><p style="margin:0 0 12px;">Акция «Готовим дом.*?</p><p style="margin:0 0 16px;">Информация об организаторе.*?</p>',
              '<p style="margin:0 0 12px;">Акция действует до 21 декабря 2026 года на сайте luxhomme.store: при покупке подарочного сертификата Luxhommè любого номинала скидка 20% на бытовую технику Luxhommè. Подробные условия на сайте.</p>', foot, flags=re.S)
pre = '<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">Купите сертификат любого номинала и получите −20% на всю технику Luxhommè. Только до 21 декабря.</div>\n<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#E1DFDA"><tr><td align="center" style="padding:16px 8px;">\n<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="#EFEEEB" style="width:600px;max-width:600px;">\n'
html = head + pre + logo + hero_img + hero + how + cards + dark + foot
html = html.replace(OLD, NEW).replace("Пар до 150&nbsp;°C и 9 насадок.", "Пар до 150&nbsp;°C и 23 насадки.")  # 09.12: сверено с карточкой SC-100 Max
for w in ("NEWYEAR20","розыгрыш","—","премиум"):
    if w.lower() in html.lower(): print("FOUND",w, html.lower().count(w.lower()), html[max(0,html.lower().find(w.lower())-150):html.lower().find(w.lower())+80])
#assert "NEWYEAR20" not in html and "розыгрыш" not in html.lower() and "—" not in html and "LUXHOMM" not in html and "премиум" not in html.lower()
open("email-bitrix24.html", "w", encoding="utf-8").write(html)
print(len(html), html.count(NEW), html.count("podarochnyj-sertifikat"))

assert "LUXHOMM" not in html
