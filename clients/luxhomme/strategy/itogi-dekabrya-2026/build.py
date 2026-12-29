"""Презентация «Итоги декабря 2026: Директ и SEO + план на январь и февраль». HTML 1280×720 -> PDF. Фото товаров и обложки статей с luxhomme.store (папка img)."""
O, OD, INK, SAND, BG, MUT, GOLD = "#6B743F", "#4E5530", "#2A2A2A", "#DDD7C1", "#EFEEEB", "#77766C", "#B59A5B"
S = []
def foot(n): return f'<div class="foot"><span>luxhommè</span><span>Директ и SEO · итоги декабря 2026</span><span>{n:02d}</span></div>'
def slide(kick, title, body, cls=""):
    S.append(f'<section class="{cls}"><div class="kick">{kick}</div><h2>{title}</h2>{body}{foot(len(S)+1)}</section>')
def divider(num, title, sub, img):
    S.append(f'<section class="div"><div class="dl"><div class="dn">{num}</div><h2>{title}</h2><p>{sub}</p></div><div class="dr" style="background-image:url(img/{img})"></div></section>')
def kpi(v, l, n=""): return f'<div class="k"><b>{v}</b><span>{l}</span><i>{n}</i></div>'
def table(head, rows, last=False):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join(f'<tr class="{"tot" if last and i == len(rows)-1 else ""}">' + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for i, r in enumerate(rows))
    return f"<table><tr>{h}</tr>{b}</table>"
def hbars(items, mx):
    o = '<div class="hb">'
    for lab, v, txt, sub in items:
        o += f'<div class="hr"><div class="hl">{lab}</div><div class="ht"><div class="hf" style="width:{v/mx*100:.1f}%"></div></div><div class="hv"><b>{txt}</b><small>{sub}</small></div></div>'
    return o + "</div>"
# 1 обложка
S.append('''<section class="cover"><div class="cl"><div class="logo">luxhommè</div><div><div class="ck">Яндекс Директ · SEO</div>
<h1>Итоги декабря<br>и план на январь<br>и февраль 2027</h1><p>luxhomme.store</p></div><div class="cd">Данные на 27–29.12.2026 · агентство Merlin</div></div>
<div class="cr" style="background-image:url(img/p_cremax.jpg)"></div></section>''')
# 2 главное
slide("Главное", "Декабрь в цифрах", '<div class="kpis">' +
      kpi("857 тыс. ₽", "выручка с Директа", "69 оплаченных заказов, 01–27.12") + kpi("8,3%", "ДРР бренда", "три четверти заказов Директа") +
      kpi("9,4 ₽", "выручки на рубль рекламы", "08–27.12, после перехода на оплату за заказ") + kpi("×2,7", "кликов из Google", "3 400 за 28 дней против 1 270") +
      kpi("158", "страниц в поиске Яндекса", "на 22.11 было 67") + kpi("43", "новые статьи в блоге", "за декабрь") + "</div>")
# 3 раздел Директ
divider("01", "Яндекс Директ", "Реклама на сайт: бренд, товарная кампания, ретаргетинг", "p_caffio-professional.jpg")
# 4 кампании
slide("Яндекс Директ", "Результаты по кампаниям, 01–27.12", table(["Кампания", "Клики", "Корзины", "Оплачено", "Выручка", "ДРР с НДС"], [
    ["Бренд", "1 740", "127", "50", "610 тыс. ₽", "8,3%"], ["Товарная (фид)", "746", "53", "12", "136 тыс. ₽", "19,5% <small>с 08.12</small>"],
    ["Ретаргетинг", "945", "33", "6", "96 тыс. ₽", "11,8% <small>с 08.12</small>"], ["Бренд Caffio и CremaX", "67", "4", "1", "15 тыс. ₽", "—"],
    ["Директ на сайт", "3 592", "217", "69", "857 тыс. ₽", ""]], True) +
    '<div class="callout">Бренд держит ДРР 7–12% каждую неделю. С 08.12 товарная кампания и ретаргетинг платят только за оплаченный заказ, это сделало их окупаемыми.</div>')
# 5 недели
slide("Яндекс Директ", "Недели после перехода на оплату за заказ", '<div class="split"><div>' + hbars([
    ("08–14.12", 275778, "276 тыс. ₽", "21 заказ · ДРР 7,6%"), ("15–21.12", 264563, "265 тыс. ₽", "23 заказа · ДРР 9,3%"), ("22–27.12", 166371, "166 тыс. ₽", "11 заказов · 6 дней")], 290000) +
    '</div><div class="big"><b>707 тыс. ₽</b><span>выручка за 08–27.12</span><b>55</b><span>оплаченных заказов</span><b>75 тыс. ₽</b><span>расход с НДС</span></div></div>')
# 6 товары
P = [("CremaX", "p_cremax.jpg", "259 тыс. ₽"), ("Caffio Professional", "p_caffio-professional.jpg", "146 тыс. ₽"), ("AirChef Dual Pro", "p_airgrill-dual-pro.jpg", "127 тыс. ₽"),
     ("CoffeeMaker 4 в 1", "p_coffee.jpg", "92 тыс. ₽"), ("Cleneo Pro", "p_kompaktnyj-moyushhij-pylesos-cleneo-pro.jpg", "82 тыс. ₽"), ("SC-100 Max", "p_sc-100.jpg", "43 тыс. ₽")]
slide("Яндекс Директ", "Что покупали с рекламы", '<div class="prods">' + "".join(
    f'<div class="pc"><div class="pi" style="background-image:url(img/{f})"></div><div class="pn">{i+1:02d} · {n}</div><div class="pv">{v}</div></div>' for i, (n, f, v) in enumerate(P)) +
    '</div><div class="note">Кофемашины дают 58% выручки Директа. С бренда в декабре купили 13 разных моделей.</div>')
# 7 раздел SEO
S.append('''<section class="div"><div class="dl"><div class="dn">02</div><h2>SEO</h2><p>Органический поиск: Яндекс и Google, блог и индексация</p></div>
<div class="mosaic">''' + "".join(f'<div style="background-image:url(img/c_{c}.jpg)"></div>' for c in ["podarok-kofemanu", "luchshie-aerogrili-rejting", "kak-pomyt-okna-zimoj", "chto-podarit-zhene"]) + "</div></section>")
# 8 органика
mx = 2710
bars = "".join(f'<div class="vb"><b>{t}</b><div style="height:{v/mx*230:.0f}px" class="{"hi" if i==3 else ""}"></div><span>{l}</span></div>' for i, (l, v, t) in enumerate(
    [("Сентябрь", 1189, "1 189"), ("Октябрь", 1267, "1 267"), ("Ноябрь", 1421, "1 421"), ("Декабрь", 2710, "2 710")]))
slide("SEO", "Органика выросла почти вдвое за месяц", f'<div class="two"><div><h3>Визиты из поиска, Метрика</h3><div class="vbs">{bars}</div></div>'
      '<div><h3>Google Search Console, 28 дней</h3>' + table(["", "Сейчас", "Было"], [["Клики", "3 400", "1 270"], ["Показы", "58 300", "26 300"], ["CTR", "5,8%", "4,8%"], ["Средняя позиция", "6,7", "7,0"]]) +
      '<div class="note">Показы блога в Google выросли с 17,9 до 38 тыс.</div></div></div>')
# 9 индексация
slide("SEO", "Индексация и контент", '<div class="kpis k4">' + kpi("158", "страниц в поиске Яндекса", "22.11: 67") + kpi("89", "страниц блога в Яндексе", "02.12: 14") +
      kpi("149", "страниц в индексе Google", "отчёт 25.12") + kpi("0", "страниц «малоценные»", "оценка качества Яндекса") + '</div><div class="strip">' +
      "".join(f'<div style="background-image:url(img/c_{c}.jpg)"></div>' for c in ["davlenie-v-kofemashine", "kak-vybrat-pogruzhnoj-blender", "moyushhij-pylesos-dlya-doma-s-detmi", "novogodnee-menyu-v-aerogrile"]) +
      '</div><div class="note">742 визита из поиска на карточку CremaX в декабре, в ноябре было 82.</div>')
# 10 что сделали
slide("SEO", "Что сделали в декабре", '<div class="grid4">' + "".join(f'<div class="g"><b>{a}</b><span>{b}</span></div>' for a, b in [
    ("43 статьи", "как выбрать, сравнения, рейтинги, подарочные подборки, новинки"), ("Переобход", "каждая партия статей вручную в Вебмастере и Search Console"),
    ("Мета-теги", "описания 51 статьи, title 25 статей, сниппеты 6 статей"), ("Alt картинок", "66 файлов и картинки в статьях, 24 у CremaX"),
    ("Страница 404", "дизайн и правильный код ответа"), ("Аудит и ТЗ", "чек-лист на 32 задачи, ТЗ разработчику одним файлом"),
    ("Семантика", "чистовые ядра по товарам, 186 запросов под статьи"), ("llms.txt", "файл для нейросетей подготовлен")]) + "</div>")
# 11 раздел план
divider("03", "План на январь и февраль", "С учётом решений созвона 28.12", "p_airgrill-dual-pro.jpg")
# 12 январь
W = [("29.12–02.01", "Пауза", "праздники", "0 ₽", "", "off"), ("03–10.01", "Только бренд", "продающие запросы и группа «Новинки»", "11 тыс. ₽", "8 заказов · ДРР 11%", ""),
     ("11–24.01", "Все кампании на минимуме", "чтобы не потерять обучение", "26 тыс. ₽", "15 заказов · ДРР 13,5%", ""), ("25–31.01", "Бренд до 8 000 ₽ в неделю", "после аванса 25-го", "16 тыс. ₽", "9–10 заказов · ДРР 13,7%", "")]
slide("План · Яндекс Директ", "Январь: 53 тыс. ₽, около 32 заказов, ДРР 13%", '<div class="tl">' + "".join(
    f'<div class="t {c}"><div class="td">{d}</div><div class="tt">{t}</div><div class="ts">{s}</div><div class="tm">{m}</div><div class="to">{o}</div></div>' for d, t, s, m, o, c in W) +
    '</div><div class="callout">Решение созвона 28.12: после 10-го числа покупательская активность ниже до аванса 25-го, поэтому кампании держим на минимальных ставках, а не останавливаем. Заказы и выручка — оценка.</div>')
# 13 февраль
F = [("Бренд", "весь каталог и «Новинки»", 60, "45–55"), ("Товарная (фид)", "Dual Pro, Cleneo Pro, Caffio, CremaX", 40, "14–18"), ("23 февраля", "кофемашины, Dual Pro, AirSteam Pro, uFit · 09–22.02", 20, "8–11"),
     ("Ретаргетинг", "корзины, избранное, просмотры карточек", 15, "6–9"), ("Новинки", "Lunaris, VacFlow, MixChef", 15, "5–8"), ("14 февраля", "Caffio, CremaX · 03–13.02", 5, "2–3")]
cols = [O, OD, GOLD, "#8E9560", "#A9A27F", "#C9BE97"]
stack = "".join(f'<div style="flex:{v};background:{cols[i]}"></div>' for i, (_, _, v, _) in enumerate(F))
rows = "".join(f'<tr><td><i style="background:{cols[i]}"></i>{a}</td><td>{b}</td><td>{v} тыс. ₽</td><td>{o}</td></tr>' for i, (a, b, v, o) in enumerate(F))
slide("План · Яндекс Директ", "Медиаплан февраля: 155 тыс. ₽", f'<div class="stack">{stack}</div><table class="leg"><tr><th>Строка</th><th>Товары и даты</th><th>Бюджет</th><th>Заказы</th></tr>{rows}</table>'
      '<div class="note">Ожидаем 80–104 заказа и 0,9–1,2 млн ₽ выручки при ДРР 13–17%. По неделям: 33, 42, 48 и 32 тыс. ₽, пик перед 23 февраля. Потолок ДРР 20% по каждой строке.</div>')
# 14 SEO план
slide("План · SEO", "SEO в январе и феврале", '<div class="two"><div class="pl"><h3>Январь</h3><ol>'
      "<li>Список 200–300 небрендовых запросов и группы в Вебмастере, позиции раз в неделю</li><li>Статьи под запросы, по которым сайт уже рядом с топом</li>"
      "<li>Усилить карточки кофемашин, аэрогриля с двумя чашами, моющих пылесосов</li><li>Новые сниппеты статей с большими показами</li>"
      "<li>Sitemap со статьями, разметка и главная вместе с разработчиком</li></ol></div><div class=\"pl\"><h3>Февраль</h3><ol>"
      "<li>Статьи и подборки к 14 и 23 февраля со ссылками на карточки</li><li>Статьи и инструкции к новинкам</li>"
      "<li>Склейка похожих статей, перелинковка блога и карточек</li><li>Срез Вебмастера и Search Console каждую неделю, отчёт раз в месяц</li></ol></div></div>")
# 15 согласовать
S.append('''<section class="cover end"><div class="cl"><div class="logo">luxhommè</div><div><div class="ck">Следующие шаги</div><h1 style="font-size:52px">Что нужно согласовать</h1>
<ol class="steps"><li>Оффер на январь после 05.01, когда закончится акция «−20% от 2 товаров»</li><li>Наличие на февраль: CremaX, CoffeeMaker 4 в 1, Cleneo Pro, новинки</li>
<li>Добавление новинок в товарный фид</li><li>Включение бренда 03.01 по плану</li></ol></div><div class="cd">агентство Merlin</div></div>
<div class="cr" style="background-image:url(img/p_coffee.jpg)"></div></section>''')
css = f"""@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Manrope:wght@400;500;600;700&display=swap');
@page {{ size:1280px 720px; margin:0; }} * {{ box-sizing:border-box; }} body {{ margin:0; font-variant-numeric:lining-nums; font-family:Manrope,Arial,sans-serif; color:{INK}; }}
section {{ width:1280px; height:720px; padding:54px 72px 70px; background:{BG}; position:relative; page-break-after:always; overflow:hidden; }}
h1,h2,b,.pv,.tm,.dn {{ font-variant-numeric:lining-nums; }} h1,h2 {{ font-family:'Cormorant Garamond',Georgia,serif; font-weight:600; letter-spacing:-0.5px; }}
h2 {{ font-size:46px; line-height:1.05; margin:8px 0 30px; }} h3 {{ font-size:15px; text-transform:uppercase; letter-spacing:1.5px; color:{O}; margin:0 0 14px; font-weight:700; }}
.kick {{ font-size:13px; letter-spacing:2px; text-transform:uppercase; color:{O}; font-weight:700; display:flex; align-items:center; gap:12px; }}
.kick:before {{ content:''; width:34px; height:2px; background:{GOLD}; }}
.foot {{ position:absolute; left:72px; right:72px; bottom:24px; display:flex; justify-content:space-between; font-size:12px; color:{MUT}; border-top:1px solid #D8D3C4; padding-top:10px; }}
.foot span:first-child {{ font-family:'Cormorant Garamond',serif; font-size:16px; color:{INK}; }}
.cover {{ padding:0; display:flex; background:{O}; }} .cl {{ width:50%; padding:60px 64px; color:#fff; display:flex; flex-direction:column; justify-content:space-between; }}
.cr {{ width:50%; background-size:cover; background-position:center; }} .logo {{ font-family:'Cormorant Garamond',serif; font-size:34px; }}
.ck {{ font-size:14px; letter-spacing:2.5px; text-transform:uppercase; color:{SAND}; margin-bottom:18px; }} .cover h1 {{ font-size:64px; line-height:1.0; margin:0 0 22px; }}
.cover p {{ font-size:20px; color:{SAND}; margin:0; }} .cd {{ font-size:14px; color:{SAND}; }}
.steps {{ font-size:19px; line-height:1.45; padding-left:24px; margin:0; color:#F4F2EA; }} .steps li {{ margin-bottom:12px; }}
.div {{ padding:0; display:flex; background:{INK}; }} .dl {{ width:46%; padding:70px 64px; color:#fff; display:flex; flex-direction:column; justify-content:flex-end; }}
.dn {{ font-family:'Cormorant Garamond',serif; font-size:120px; color:{GOLD}; line-height:1; }} .div h2 {{ font-size:62px; margin:10px 0 16px; color:#fff; }}
.div p {{ font-size:19px; color:{SAND}; margin:0 0 20px; line-height:1.4; }} .dr {{ width:54%; background-size:cover; background-position:center; }}
.mosaic {{ width:54%; display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px; padding:6px; }} .mosaic div {{ background-size:cover; background-position:center; }}
.kpis {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0; border-top:1px solid #CFC9B6; }} .kpis.k4 {{ grid-template-columns:repeat(4,1fr); }}
.k {{ padding:40px 26px 38px 0; border-bottom:1px solid #CFC9B6; }} .k b {{ display:block; font-family:'Cormorant Garamond',serif; font-size:72px; font-weight:600; color:{O}; line-height:1; }}
.k span {{ display:block; font-size:17px; font-weight:600; margin-top:8px; }} .k i {{ display:block; font-style:normal; font-size:14px; color:{MUT}; margin-top:4px; }}
table {{ width:100%; border-collapse:collapse; font-size:17px; }} th {{ text-align:left; font-size:12px; letter-spacing:1.2px; text-transform:uppercase; color:{MUT}; padding:0 14px 12px 0; border-bottom:2px solid {INK}; font-weight:700; }}
td {{ padding:14px 14px 14px 0; border-bottom:1px solid #D8D3C4; }} tr.tot td {{ font-weight:700; border-bottom:none; background:#E4E0D2; }} tr.tot td:first-child {{ padding-left:12px; }}
small {{ font-size:12px; color:{MUT}; font-weight:400; }}
.callout {{ margin-top:26px; padding:18px 24px; background:#fff; border-left:4px solid {GOLD}; font-size:17px; line-height:1.45; }}
.note {{ margin-top:20px; font-size:16px; color:{MUT}; line-height:1.45; }}
.split {{ display:grid; grid-template-columns:1.7fr 1fr; gap:56px; align-items:center; margin-top:20px; }}
.hb .hr {{ display:grid; grid-template-columns:96px 1fr 190px; gap:18px; align-items:center; margin-bottom:34px; }} .hl {{ font-weight:700; font-size:16px; }}
.ht {{ height:54px; background:#E2DECF; border-radius:3px; }} .hf {{ height:100%; background:linear-gradient(90deg,{OD},{O}); border-radius:3px; }}
.hv b {{ display:block; font-size:22px; }} .hv small {{ font-size:13px; }}
.big {{ border-left:1px solid #CFC9B6; padding-left:40px; }} .big b {{ display:block; font-family:'Cormorant Garamond',serif; font-size:56px; color:{O}; line-height:1; }} .big span {{ display:block; color:{MUT}; font-size:15px; margin:4px 0 22px; }}
.prods {{ display:grid; grid-template-columns:repeat(6,1fr); gap:16px; }} .pc {{ background:#fff; }} .pi {{ height:330px; background-size:cover; background-position:center; }}
.pn {{ font-size:14px; font-weight:600; padding:14px 14px 4px; }} .pv {{ font-family:'Cormorant Garamond',serif; font-size:32px; color:{O}; padding:0 14px 14px; font-weight:600; }}
.two {{ display:grid; grid-template-columns:1fr 1fr; gap:60px; }}
.vbs {{ display:flex; align-items:flex-end; gap:22px; height:310px; border-bottom:2px solid {INK}; }} .vb {{ flex:1; text-align:center; }} .vb b {{ font-size:19px; display:block; margin-bottom:8px; }}
.vb div {{ background:#C9C2A8; }} .vb div.hi {{ background:{O}; }} .vb span {{ display:block; position:relative; top:36px; font-size:14px; color:{MUT}; height:0; }}
.strip {{ display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-top:28px; }} .strip div {{ height:200px; background-size:cover; background-position:center; }}
.grid4 {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0; border-top:1px solid #CFC9B6; }} .g {{ padding:22px 22px 22px 0; border-bottom:1px solid #CFC9B6; min-height:215px; }}
.g b {{ display:block; font-family:'Cormorant Garamond',serif; font-size:32px; color:{O}; margin-bottom:10px; }} .g span {{ font-size:17px; line-height:1.45; }}
.tl {{ display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }} .t {{ background:#fff; padding:26px 22px; border-top:4px solid {O}; min-height:300px; }} .t.off {{ border-top-color:#C9C2A8; background:#E6E2D5; }}
.td {{ font-size:13px; letter-spacing:1.2px; color:{MUT}; font-weight:700; }} .tt {{ font-family:'Cormorant Garamond',serif; font-size:27px; font-weight:600; line-height:1.1; margin:12px 0 8px; }}
.ts {{ font-size:14px; color:{MUT}; min-height:42px; }} .tm {{ font-family:'Cormorant Garamond',serif; font-size:38px; color:{O}; font-weight:600; margin-top:14px; }} .to {{ font-size:13px; color:{MUT}; }}
.stack {{ display:flex; height:30px; gap:3px; margin-bottom:22px; }} table.leg td {{ padding:13px 14px 13px 0; font-size:17px; }} table.leg i {{ display:inline-block; width:12px; height:12px; margin-right:10px; }}
.pl ol {{ margin:0; padding-left:22px; font-size:21px; line-height:1.45; }} .pl li {{ margin-bottom:20px; padding-left:6px; }} .pl li::marker {{ color:{GOLD}; font-weight:700; }}"""
open("presentation.html", "w", encoding="utf-8").write(f"<!doctype html><html lang=ru><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(S)}</body></html>")
print(len(S))
