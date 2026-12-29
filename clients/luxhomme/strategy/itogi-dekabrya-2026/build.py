"""Презентация «Итоги декабря 2026: Директ и SEO + план на январь и февраль». HTML 1280×720 -> PDF (Playwright). Только достижения и план."""
O, INK, SAND, BG, MUT = "#6B743F", "#2A2A2A", "#DDD7C1", "#EFEEEB", "#66665D"
def bars(items, mx, unit="", h=230, color=O):
    w = 100 / len(items)
    out = '<div style="display:flex;align-items:flex-end;gap:18px;height:%dpx;margin-top:10px;">' % h
    for lab, v, txt in items:
        out += (f'<div style="flex:1;text-align:center;"><div style="font-weight:700;font-size:18px;margin-bottom:6px;">{txt}</div>'
                f'<div style="background:{color};height:{int(v/mx*(h-70))}px;border-radius:8px 8px 0 0;"></div>'
                f'<div style="font-size:14px;color:{MUT};margin-top:8px;">{lab}</div></div>')
    return out + "</div>"
def table(head, rows, bold_last=False):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = ""
    for i, r in enumerate(rows):
        st = ' style="font-weight:700;background:#F4F2EA;"' if bold_last and i == len(rows) - 1 else ""
        b += f"<tr{st}>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>"
    return f"<table><tr>{h}</tr>{b}</table>"
def kpi(v, l, note=""):
    return f'<div class="k"><b>{v}</b><span>{l}</span>{f"<i>{note}</i>" if note else ""}</div>'
S = []
def slide(title, body, kicker=""):
    S.append(f'<section><div class="kick">{kicker}</div><h2>{title}</h2>{body}<div class="foot">Luxhommè · Директ и SEO · декабрь 2026</div></section>')
# 1
S.append(f'''<section class="cover"><div class="logo">luxhommè</div><h1>Итоги декабря 2026<br>и план на январь и февраль</h1>
<p>Яндекс Директ на сайт и SEO luxhomme.store</p><p class="d">Данные на 27–29.12.2026 · агентство Merlin</p></section>''')
# 2
slide("Декабрь в цифрах", '<div class="kpis">' + kpi("857 тыс. ₽", "выручка с Директа", "69 оплаченных заказов, 01–27.12") + kpi("8,3%", "ДРР бренда", "3/4 заказов Директа") +
      kpi("7,6–9,3%", "ДРР Директа", "недели 08–21.12 после перевода на оплату за заказ") + kpi("×2,7", "кликов из Google", "3 400 за 28 дней против 1 270") +
      kpi("158", "страниц в индексе Яндекса", "на 22.11 было 67") + kpi("43", "новые статьи в блоге", "в декабре, всего 102") + "</div>", "Главное")
# 3
slide("Директ: результаты по кампаниям", table(["Кампания", "Клики", "Корзины", "Оплачено", "Выручка", "ДРР с НДС"], [
    ["Бренд", "1 740", "127", "50", "610 тыс. ₽", "8,3%"], ["Товарная (фид)", "746", "53", "12", "136 тыс. ₽", "19,5% с 08.12"],
    ["Ретаргетинг", "945", "33", "6", "96 тыс. ₽", "11,8% с 08.12"], ["Бренд Caffio и CremaX", "67", "4", "1", "15 тыс. ₽", ""],
    ["Директ на сайт", "3 592", "217", "69", "857 тыс. ₽", ""]], True) +
    '<p class="note">Бренд стабильно держит ДРР 7–12% каждую неделю. С 08.12 товарная и ретаргетинг платят только за оплаченный заказ, это сделало их окупаемыми.</p>', "Яндекс Директ")
# 4
slide("Директ: недели после перехода на оплату за заказ", bars([("08–14.12", 275778, "276 тыс. ₽<br><small>21 заказ · ДРР 7,6%</small>"), ("15–21.12", 264563, "265 тыс. ₽<br><small>23 заказа · ДРР 9,3%</small>"),
    ("22–27.12", 166371, "166 тыс. ₽<br><small>11 заказов · 6 дней</small>")], 300000) +
    '<p class="note">За 08–27.12: 55 оплаченных заказов на 707 тыс. ₽ при расходе 75 тыс. ₽ с НДС. На каждый рубль рекламы пришлось 9,4 ₽ выручки.</p>', "Яндекс Директ")
# 5
slide("Директ: что покупали", bars([("CremaX", 259415, "259 тыс."), ("Caffio Professional", 145993, "146 тыс."), ("AirChef Dual Pro", 126517, "127 тыс."),
    ("CoffeeMaker 4в1", 92404, "92 тыс."), ("Cleneo Pro", 82157, "82 тыс."), ("SC-100 Max", 43383, "43 тыс.")], 260000) +
    '<p class="note">Кофемашины дают больше половины выручки Директа. Бренд продаёт весь каталог: в декабре с него купили 13 разных моделей.</p>', "Яндекс Директ")
# 6
slide("SEO: органика растёт", '<div class="two"><div><h3>Визиты из поиска, Метрика</h3>' + bars([("Сентябрь", 1189, "1 189"), ("Октябрь", 1267, "1 267"), ("Ноябрь", 1421, "1 421"), ("Декабрь", 2710, "2 710")], 2710, h=250) +
    '</div><div><h3>Google Search Console, 28 дней</h3>' + table(["", "Сейчас", "Было"], [["Клики", "3 400", "1 270"], ["Показы", "58 300", "26 300"], ["CTR", "5,8%", "4,8%"], ["Позиция", "6,7", "7,0"]]) +
    '<p class="note">Показы блога выросли с 17,9 до 38 тыс.</p></div></div>', "SEO")
# 7
slide("SEO: индексация и контент", '<div class="kpis">' + kpi("158", "страниц в поиске Яндекса", "22.11: 67") + kpi("89", "страниц блога в Яндексе", "02.12: 14") + kpi("149", "страниц в индексе Google", "") +
      kpi("43", "статьи за декабрь", "обзоры, рейтинги, подарки, новинки") + kpi("0", "страниц «малоценные»", "оценка качества Яндекса") + kpi("742", "визита на CremaX из поиска", "в ноябре 82") + "</div>", "SEO")
# 8
slide("SEO: что сделали в декабре", '<div class="two"><ul>'
      "<li><b>43 статьи</b>: как выбрать, сравнения, рейтинги с моделями Ozon, подарочные подборки, статьи о новинках</li>"
      "<li><b>Ручной переобход</b> каждой партии статей в Вебмастере и Search Console</li>"
      "<li><b>Страница 404</b>: дизайн и правильный код ответа</li>"
      "<li><b>Мета-теги</b>: описания 51 статьи, title 25 статей, сниппеты 6 статей</li></ul><ul>"
      "<li><b>Alt картинок</b>: 66 файлов и картинок в статьях, 24 у CremaX</li>"
      "<li><b>Аудит и ТЗ</b>: чек-лист на 32 задачи, ТЗ разработчику одним файлом</li>"
      "<li><b>Семантика</b>: чистовая ядра по товарам, 186 информационных запросов под статьи</li>"
      "<li><b>llms.txt</b> для нейросетей подготовлен</li></ul></div>", "SEO")
# 9
slide("План Директа на январь", table(["Неделя", "Что крутится", "Расход с НДС", "Заказы", "Выручка", "ДРР"], [
    ["29.12–02.01", "пауза", "0", "—", "—", "—"], ["03–10.01", "только бренд: продающие запросы и «Новинки»", "11 тыс. ₽", "8", "98 тыс. ₽", "11%"],
    ["11–24.01", "все кампании на минимальных ставках, чтобы не потерять обучение", "26 тыс. ₽", "15", "192 тыс. ₽", "13,5%"],
    ["25–31.01", "после аванса: бренд до 8 000 ₽ в неделю", "16 тыс. ₽", "9,5", "119 тыс. ₽", "13,7%"], ["Январь", "", "53 тыс. ₽", "32", "409 тыс. ₽", "13%"]], True) +
    '<p class="note">Решение созвона 28.12: после 10-го числа покупательская активность ниже до аванса 25-го, поэтому держим кампании на минимуме, а не останавливаем. Заказы и выручка — оценка.</p>', "План")
# 10
slide("Медиаплан Директа на февраль: 155 тыс. ₽", table(["Строка", "Товары", "Даты", "Бюджет", "Заказы"], [
    ["Бренд", "весь каталог + «Новинки»", "01–28.02", "60 тыс. ₽", "45–55"], ["Товарная (фид)", "Dual Pro, Cleneo Pro, Caffio, CremaX", "01–28.02", "40 тыс. ₽", "14–18"],
    ["Ретаргетинг (новый)", "корзины, избранное, просмотры карточек", "01–28.02", "15 тыс. ₽", "6–9"], ["Новинки", "Lunaris, VacFlow, MixChef", "01–28.02", "15 тыс. ₽", "5–8"],
    ["14 февраля", "Caffio, CremaX", "03–13.02", "5 тыс. ₽", "2–3"], ["23 февраля", "Caffio, CremaX, Dual Pro, AirSteam Pro, uFit", "09–22.02", "20 тыс. ₽", "8–11"],
    ["Февраль", "", "", "155 тыс. ₽", "80–104"]], True) + '<p class="note">Ожидаем 0,9–1,2 млн ₽ выручки при ДРР 13–17%. Пик бюджета 16–22.02, перед 23 февраля. Потолок ДРР 20% по каждой строке.</p>', "План")
# 11
slide("План SEO на январь и февраль", '<div class="two"><div><h3>Январь</h3><ul>'
      "<li>Список 200–300 небрендовых запросов и группы в Вебмастере, позиции раз в неделю</li>"
      "<li>Статьи под запросы, по которым сайт уже рядом с топом</li>"
      "<li>Усилить карточки кофемашин, аэрогриля с двумя чашами, моющих пылесосов</li>"
      "<li>Новые сниппеты статей с большими показами</li>"
      "<li>Sitemap со статьями, разметка и главная вместе с разработчиком</li></ul></div><div><h3>Февраль</h3><ul>"
      "<li>Статьи и подборки к 14 и 23 февраля, ссылки на карточки</li>"
      "<li>Статьи и HTML-инструкции к новинкам</li>"
      "<li>Склейка статей-дублей, перелинковка блога и карточек</li>"
      "<li>Срез Вебмастера и Search Console каждую неделю, отчёт раз в месяц</li></ul></div></div>", "План")
# 12
slide("Что нужно согласовать", "<ul class='big'><li>Оффер на январь после 05.01, когда закончится акция «−20% от 2 товаров»</li>"
      "<li>Наличие на февраль: CremaX, CoffeeMaker 4в1, Cleneo Pro, новинки</li>"
      "<li>Добавление новинок в товарный фид</li><li>Включение бренда 03.01 по плану</li></ul>", "Следующие шаги")
css = f"""@page {{ size:1280px 720px; margin:0; }} body {{ margin:0; font-family:Arial,Helvetica,sans-serif; color:{INK}; }}
section {{ width:1280px; height:720px; box-sizing:border-box; padding:56px 72px; background:{BG}; position:relative; page-break-after:always; overflow:hidden; }}
.cover {{ background:{O}; color:#fff; padding-top:150px; }} .cover h1 {{ font-size:54px; line-height:1.15; margin:24px 0; }} .cover p {{ font-size:22px; color:{SAND}; margin:6px 0; }} .cover .d {{ font-size:16px; margin-top:40px; }}
.logo {{ font-size:30px; letter-spacing:1px; }} .kick {{ color:{O}; font-weight:700; font-size:15px; text-transform:none; }} h2 {{ font-size:36px; margin:6px 0 24px; }} h3 {{ font-size:19px; margin:0 0 8px; color:{O}; }}
.kpis {{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }} .k {{ background:#fff; border-radius:16px; padding:22px 24px; }} .k b {{ display:block; font-size:40px; color:{O}; }} .k span {{ display:block; font-size:18px; margin-top:4px; }} .k i {{ display:block; font-style:normal; font-size:14px; color:{MUT}; margin-top:6px; }}
table {{ width:100%; border-collapse:collapse; background:#fff; border-radius:12px; overflow:hidden; font-size:17px; }} th {{ background:{SAND}; text-align:left; padding:10px 14px; font-size:15px; }} td {{ padding:10px 14px; border-top:1px solid #E8E4DA; }}
.note {{ font-size:17px; color:{MUT}; margin-top:18px; line-height:1.45; }} .two {{ display:grid; grid-template-columns:1fr 1fr; gap:36px; }}
ul {{ margin:0; padding-left:22px; font-size:18px; line-height:1.5; }} li {{ margin-bottom:10px; }} ul.big {{ font-size:24px; line-height:1.6; }}
.foot {{ position:absolute; bottom:22px; left:72px; font-size:12px; color:{MUT}; }} small {{ font-weight:400; color:{MUT}; font-size:13px; }}"""
open("presentation.html", "w", encoding="utf-8").write(f"<!doctype html><html lang=ru><head><meta charset=utf-8><style>{css}</style></head><body>{''.join(S)}</body></html>")
print(len(S))
