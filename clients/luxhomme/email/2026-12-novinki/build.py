"""Письмо «Новинки Luxhommè» (декабрь 2026): 5 моделей без разделения на цвет. Шаблон: письмо 23.12 «Вдвоём легче».
28.12: 4 модели из /catalog (чайника там нет), ссылки на карточки."""
import re
SRC = "../2026-12-23-vdvoyom-legche/email-bitrix24.html"
t = open(SRC, encoding="utf-8").read()
OLD, NEW = "vdvoyom20_2026_12_23", "novinki_2026_12"
SUBJ = "Пылесос, который моет себя сам, и ещё 3 новинки"
PRE = "Lunaris сам промывает валик на станции. А ещё лёгкий VacFlow и блендеры MixChef 8 в 1 и 4 в 1. Уже на сайте."
head = re.sub(r"<title>.*?</title>", f"<title>{SUBJ}</title>", t[:t.find("<body")], flags=re.S)
logo = t[t.find('<tr><td class="pad" bgcolor="#6B743F" style="padding:26px 36px 24px;">'):t.find('<tr><td bgcolor="#6B743F" style="font-size:0;line-height:0;">')]
foot = t[t.find('<tr><td style="padding:24px 30px 30px;'):]
# после публикации карточек: заменить "/catalog" на "/products/<slug>"
LINKS = {"lunaris": "/products/pylesos-vertikalnyj-besprovodnoj-moyushhij-s-samoochistkoj-wh-lunaris",
         "vacflow": "/products/vertikalnyj-besprovodnoj-suhoj-pylesos-vacflow-black",
         "mixchef-pro": "/products/blender-pogruzhnoj-s-chashej-i-nasadkami-8v1-mixchef-pro",
         "mixchef": "/products/blender-pogruzhnoj-s-chashej-i-nasadkami-4v1-mixchef"}  # 28.12: опубликованы, в /catalog; чайника Temp Control в каталоге нет
U = lambda path, c: f"https://luxhomme.store{path}?utm_source=crm&amp;utm_medium=email&amp;utm_campaign={NEW}&amp;utm_content={c}"
btn = lambda href, text, bg, fg: (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
        f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{fg};">{text}</a></td></tr></table>')
hero = f'''<tr><td class="pad" bgcolor="#6B743F" style="padding:30px 36px 36px;color:#FFFFFF;">
<p style="margin:0 0 14px;font-size:15px;line-height:21px;color:#DDD7C1;">Новинки Luxhommè</p>
<h1 class="headline" style="margin:0 0 18px;font-size:42px;line-height:48px;font-weight:bold;color:#FFFFFF;">Четыре новинки для уборки и кухни</h1>
<p style="margin:0 0 26px;font-size:17px;line-height:26px;color:#EFEEEB;">Моющий пылесос, который сам промывает валик, лёгкий пылесос для сухой уборки и два погружных блендера с насадками.</p>
{btn(U("/catalog", "hero"), "Смотреть новинки", "#EFEEEB", "#2A2A2A")}
</td></tr>'''
P = [  # key, image, alt, tag, title, text, new price, old price
 ("lunaris", "2026/12/luxhomme-email-novinki-lunaris.jpg", "Моющий пылесос Lunaris Luxhommè", "Для уборки", "Моющий пылесос Lunaris",
  "Пылесосит и моет пол за один проход. Отдельные баки для чистой и грязной воды, самоочистка валика на станции. Белый и серый.", "19 500", "22 500"),
 ("vacflow", "2026/12/luxhomme-email-novinki-vacflow.jpg", "Пылесос VacFlow Luxhommè", "Для уборки", "Пылесос VacFlow",
  "Беспроводной, 2,4 кг, легко превращается в ручной. До 60 минут работы, турбо до 32 000 Па. Чёрный и белый.", "15 600", "19 900"),
 ("mixchef-pro", "2026/12/luxhomme-email-novinki-mixchef-pro.jpg", "Блендер MixChef Pro 8 в 1 Luxhommè", "Для кухни", "Блендер MixChef Pro&nbsp;8&nbsp;в&nbsp;1",
  "Блендер и кухонный комбайн: чаша 2 л режет кубиками, шинкует и трёт. 1800 Вт, 15 скоростей и «Турбо».", "9 700", "12 900"),
 ("mixchef", "2026/12/luxhomme-email-novinki-mixchef.jpg", "Блендер MixChef 4 в 1 Luxhommè", "Для кухни", "Блендер MixChef 4&nbsp;в&nbsp;1",
  "Суп-пюре прямо в кастрюле, венчик для сливок, насадка для пюре и измельчитель 500 мл. 1800 Вт.", "5 700", "9 900"),
]
def card(k, img, alt, tag, title, text, price, old):
    h = U(LINKS[k], k)
    return (f'<td class="half" width="50%" valign="top" style="padding:7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#FFFFFF" style="table-layout:fixed;border-radius:14px;">'
      f'<tr><td style="line-height:0;font-size:0;"><a href="{h}"><img src="https://luxhomme.store/wp-content/uploads/{img}" width="258" alt="{alt}" style="display:block;width:100%;height:auto;border-radius:14px 14px 0 0;"></a></td></tr>'
      f'<tr><td style="padding:18px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">'
      f'<tr><td height="22" valign="top" style="height:22px;font-size:13px;line-height:18px;color:#6B743F;font-weight:bold;">{tag}</td></tr>'
      f'<tr><td height="54" valign="top" style="height:54px;font-size:19px;line-height:25px;font-weight:bold;">{title}</td></tr>'
      f'<tr><td height="110" valign="top" style="height:110px;font-size:14px;line-height:21px;">{text}</td></tr>'
      f'<tr><td height="34" valign="top" style="height:34px;font-size:20px;line-height:26px;font-weight:bold;">{price}&nbsp;₽ <span style="font-size:14px;font-weight:normal;color:#78746A;text-decoration:line-through;">{old}&nbsp;₽</span></td></tr>'
      f'<tr><td height="25" valign="bottom" style="height:25px;"><a href="{h}" style="font-size:15px;line-height:22px;font-weight:bold;color:#2A2A2A;text-decoration:underline;">Смотреть на сайте →</a></td></tr>'
      f'</table></td></tr></table></td>')
cta = (f'<td colspan="2" valign="top" style="padding:7px;"><table role="presentation" width="100%" height="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#DDD7C1" style="border-radius:14px;">'
       f'<tr><td style="padding:24px 20px;color:#2A2A2A;"><p style="margin:0 0 10px;font-size:22px;line-height:28px;font-weight:bold;">Возьмите два</p>'
       f'<p style="margin:0 0 20px;font-size:15px;line-height:23px;">До 5 января при покупке 2 и более товаров бытовой техники Luxhommè скидка 20% на весь заказ. Промокод не нужен.</p>'
       f'{btn(U("/catalog", "cta"), "В каталог", "#6B743F", "#FFFFFF")}</td></tr></table></td>')
cells = [card(*p) for p in P] + [cta]
rows = "".join("<tr>" + cells[i] + cells[i + 1] + "</tr>" for i in range(0, 4, 2)) + "<tr>" + cells[4] + "</tr>"
grid = (f'<tr><td class="pad" style="padding:26px 23px 30px;"><h2 class="in" style="margin:0 7px 6px;font-size:27px;line-height:33px;">Новинки</h2>'
        f'<p class="in" style="margin:0 7px 16px;font-size:15px;line-height:23px;color:#78746A;">Цены на сайте на момент отправки письма.</p>'
        f'<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">{rows}</table></td></tr>')
pre = (f'<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">{PRE}</div>\n'
       '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#E1DFDA"><tr><td align="center" style="padding:16px 8px;">\n'
       '<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="#EFEEEB" style="width:600px;max-width:600px;">\n')
html = (head + pre + logo + hero + grid + foot).replace(OLD, NEW)
for w in ("NEWYEAR20", "—", "премиум", "премиальн", "LUXHOMM"):
    assert w.lower() not in html.lower() or w == "LUXHOMM" and "LUXHOMM" not in html, w
open("email-bitrix24.html", "w", encoding="utf-8").write(html)
print(len(html), html.count(NEW), html.count("/catalog?"))
