"""PDF-график SEO-статей на декабрь 2026 из plan.json (собирает build_plan.py).
usage: python3 -I build_pdf.py <dir>   (нужен node с playwright)"""
import datetime as dt
import html
import json
import os
import subprocess
import sys

DIR = sys.argv[1]
rows = json.load(open(os.path.join(DIR, "plan.json")))
for r in rows:
    r["d"] = dt.date.fromisoformat(r["date"])
E = html.escape
WD = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
COL = {"Пылесос": "#6B743F", "Аэрогриль": "#B07A3B", "Кофемашина": "#6E4F3A", "Паровая швабра": "#4F7A86",
       "Виброплатформа": "#8A5A7A", "Подарки": "#A3533F", "Сезон": "#7D8790", "Мойщик окон": "#5C6A9A"}
num = lambda n: "" if n in (None, "") else f"{n:,}".replace(",", " ")


def need(r):
    """короткое условие для графика"""
    t = r["typ"]
    if r["status"].startswith("Опубликована"):
        return "опубликована"
    if r["status"].startswith("Черновик"):
        return "черновик готов"
    if r["status"].startswith("Текст готов"):
        return "текст готов, ждёт команды"
    if t == "Рейтинг":
        return "нужны модели конкурентов"
    if t == "Отзывы":
        return "нужны реальные отзывы"
    if not r["base"]:
        return "частоту проверить в Wordstat"
    return ""


cats = []
for r in rows:
    if r["cat"] not in cats:
        cats.append(r["cat"])
cnt = {c: sum(1 for r in rows if r["cat"] == c) for c in cats}
with_freq = sum(1 for r in rows if r["base"])
today = [r for r in rows if r["d"] == dt.date(2026, 12, 7)]

css = """
@page { size: A4 landscape; margin: 11mm 11mm 12mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: Inter, 'DejaVu Sans', sans-serif; color: #2A2A2A; font-size: 8pt; line-height: 1.32;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1 { font-size: 18pt; font-weight: 600; margin: 0 0 2mm; letter-spacing: -0.2px; }
h2 { font-size: 11pt; font-weight: 600; margin: 0 0 2mm; }
.sub { color: #78746A; font-size: 9.5pt; }
.page { page-break-after: always; }
.page:last-child { page-break-after: auto; }
.bar { height: 2mm; background: #6B743F; margin-bottom: 4mm; }
.kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4mm; margin: 4mm 0 5mm; }
.kpi { background: #EFEEEB; border-radius: 2mm; padding: 2.6mm 4mm; }
.kpi b { display: block; font-size: 16pt; font-weight: 600; color: #6B743F; line-height: 1.1; }
.kpi span { color: #5f5b52; }
.cols { display: grid; grid-template-columns: 1.05fr 1fr; gap: 8mm; }
.box { background: #EFEEEB; border-radius: 2mm; padding: 3mm 4mm; }
.box ul { margin: 0; padding-left: 4mm; }
.box li { margin-bottom: 1mm; }
.cat { display: flex; align-items: center; gap: 2.5mm; padding: 0.7mm 0; border-bottom: 0.2mm solid #DDD7C1; }
.cat:last-child { border-bottom: 0; }
.dot { width: 3mm; height: 3mm; border-radius: 50%; flex: none; }
.cat .n { margin-left: auto; font-weight: 600; }
.today { margin-top: 4mm; }
.ti { display: grid; grid-template-columns: 25mm 1fr 27mm; gap: 3mm; padding: 1mm 0; border-bottom: 0.2mm solid #DDD7C1; align-items: baseline; }
.ti .c { font-weight: 600; }
.ti .f { text-align: right; color: #5f5b52; }
/* календарь */
.cal { display: grid; grid-template-columns: repeat(7, 1fr); gap: 1.6mm; }
.wd { font-weight: 600; color: #78746A; font-size: 8pt; padding: 0 1mm 0.5mm; }
.cell { background: #EFEEEB; border-radius: 1.5mm; padding: 2.2mm 2.4mm; min-height: 82mm; }
.cell.empty { background: transparent; }
.cell.now { background: #E3E6D3; outline: 0.4mm solid #6B743F; }
.dn { font-weight: 600; font-size: 10pt; margin-bottom: 1.2mm; display: flex; justify-content: space-between; }
.dn em { font-style: normal; font-weight: 500; color: #78746A; font-size: 7.4pt; }
.it { font-size: 7.8pt; line-height: 1.25; padding-left: 2mm; border-left: 1mm solid; margin-bottom: 2.2mm; }
.it i { font-style: normal; color: #78746A; }
.legend { display: flex; flex-wrap: wrap; gap: 4mm; margin: 0 0 3mm; font-size: 7.8pt; }
.legend span { display: inline-flex; align-items: center; gap: 1.5mm; }
/* таблица */
table { width: 100%; border-collapse: collapse; font-size: 7.4pt; }
th { text-align: left; font-weight: 600; background: #DDD7C1; padding: 1.6mm 1.6mm; }
td { padding: 1.3mm 1.6mm; border-bottom: 0.2mm solid #DDD7C1; vertical-align: top; }
tr.day td { background: #EFEEEB; font-weight: 600; font-size: 8pt; padding: 1.6mm; border-bottom: 0; }
td.r { text-align: right; white-space: nowrap; }
td.cc { white-space: nowrap; }
td.cc .dot { display: inline-block; width: 2.2mm; height: 2.2mm; margin-right: 1.2mm; vertical-align: 0.1mm; }
.need { color: #A3533F; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; }
.foot { color: #78746A; font-size: 7.6pt; margin-top: 3mm; }
"""

h = [f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><title>График SEO-статей, декабрь 2026</title><style>{css}</style></head><body>"]

# --- стр. 1 ---
h.append("<section class='page'><div class='bar'></div>")
h.append("<h1>График SEO-статей блога на декабрь</h1>")
h.append("<div class='sub'>luxhomme.store · 7–31 декабря 2026 · подготовлено 07.12.2026, агентство Merlin</div>")
h.append("<div class='kpis'>"
         f"<div class='kpi'><b>{len(rows)}</b><span>статей до 31 декабря</span></div>"
         f"<div class='kpi'><b>{len(today)}</b><span>сегодня, 7 декабря</span></div>"
         "<div class='kpi'><b>4</b><span>в день с 8 по 30 декабря, 31.12 три статьи</span></div>"
         f"<div class='kpi'><b>{with_freq}</b><span>статей с частотой главного запроса в Wordstat</span></div></div>")
h.append("<div class='cols'><div>")
h.append("<h2>Как выбраны темы</h2><div class='box'><ul>"
         "<li>Каждая статья привязана к высокочастотному кластеру Wordstat: аэрогриль 4,5 млн показов в месяц, кофемашина 1,9 млн, вертикальный пылесос 482 тыс., виброплатформа 94 тыс., паровая швабра 72 тыс.</li>"
         "<li>Берём информационные запросы: как выбрать, рейтинг, отзывы, цена, сравнение, инструкция. «Купить», «цена в магазине» и «официальный сайт» ведём на карточки и каталог, не в блог.</li>"
         "<li>Внутри категории частые запросы выходят раньше, категории чередуются по дням.</li>"
         "<li>Темы сверены с 60 статьями блога: пересечения убраны или помечены, старые статьи стоят во внутренних ссылках.</li>"
         "<li>Частоты: лист «Число запросов» таблицы «План развития сайта» и выгрузка Wordstat по моющим пылесосам. Для 24 тем запроса в выгрузках нет: перед написанием проверить в Wordstat.</li>"
         "</ul></div>")
h.append("<h2 style='margin-top:5mm'>Что нужно, чтобы график выполнялся</h2><div class='box'><ul>"
         "<li>Публикация только по команде, после вычитки.</li>"
         "<li>Рейтинги с 12.12: модели конкурентов от Ксюши или Насти, характеристики из открытых источников, без «мы лучше».</li>"
         "<li>Статьи-отзывы с 10.12: выгрузка реальных отзывов с сайта и Ozon от клиента.</li>"
         "<li>Статей блога нет в sitemap: каждую новую отправлять на переобход в Вебмастере в день публикации.</li>"
         "<li>Цены и наличие проверять в день публикации. CremaX и AirSteam Pro на 07.12 нет в наличии.</li>"
         "<li>Каждой статье свои факты, таблица и фото товара: 100 однотипных текстов за месяц рискуют попасть под фильтр малополезного контента Яндекса.</li>"
         "</ul></div></div><div>")
h.append("<h2>Статьи по категориям</h2><div class='box'>")
for c in cats:
    h.append(f"<div class='cat'><span class='dot' style='background:{COL[c]}'></span>{E(c)}<span class='n'>{cnt[c]}</span></div>")
h.append("</div>")
h.append("<div class='today'><h2>Сегодня, 7 декабря</h2>")
for r in today:
    f = f"{num(r['base'])} / {num(r['exact'])}" if r["base"] else "кластер: " + r["k"].split(":")[0]
    h.append(f"<div class='ti'><span class='c' style='color:{COL[r['cat']]}'>{E(r['cat'])}</span><span>{E(r['h1'])}</span><span class='f'>{E(f)}</span></div>")
h.append("<div class='foot'>Справа частота главного запроса: базовая / точная «!» в месяц.</div></div>")
h.append("</div></div></section>")

# --- стр. 2–3: календарь, по две недели на страницу ---
start, end = dt.date(2026, 12, 7), dt.date(2026, 12, 31)
for w0, title in ((start, "7–20 декабря"), (start + dt.timedelta(days=14), "21–31 декабря")):
    h.append(f"<section class='page'><h2>Календарь публикаций: {title}</h2><div class='legend'>")
    for c in cats:
        h.append(f"<span><span class='dot' style='background:{COL[c]}'></span>{E(c)}</span>")
    h.append("</div><div class='cal'>")
    for w in WD:
        h.append(f"<div class='wd'>{w}</div>")
    for i in range(14):
        d = w0 + dt.timedelta(days=i)
        items = [r for r in rows if r["d"] == d]
        if d > end:
            h.append("<div class='cell empty'></div>")
            continue
        cls = "cell now" if d == start else "cell"
        h.append(f"<div class='{cls}'><div class='dn'>{d.day} декабря<em>{len(items)}</em></div>")
        for r in items:
            h.append(f"<div class='it' style='border-color:{COL[r['cat']]}'>{E(r['h1'])}</div>")
        h.append("</div>")
    h.append("</div></section>")

# --- стр. 3+: таблица ---
h.append("<section class='page'><h2>Статьи по дням: запросы, товары, условия</h2>")
h.append("<table><thead><tr><th>№</th><th>Категория</th><th>Заголовок (H1 и title)</th><th>Тип</th><th>Главный запрос</th>"
         "<th style='text-align:right'>Базовая</th><th style='text-align:right'>Точная</th><th>Товары</th><th>Условие</th></tr></thead><tbody>")
cur = None
for r in rows:
    if r["d"] != cur:
        cur = r["d"]
        n = sum(1 for x in rows if x["d"] == cur)
        h.append(f"<tr class='day'><td colspan='9'>{cur.day} декабря, {WD[cur.weekday()].lower()} · {n}</td></tr>")
    main = r["main"] if r["base"] else r["main"] + " (нет в выгрузке)"
    h.append(f"<tr><td>{r['n']}</td><td class='cc'><span class='dot' style='background:{COL[r['cat']]}'></span>{E(r['cat'])}</td>"
             f"<td>{E(r['h1'])}</td><td>{E(r['typ'])}</td><td>{E(main)}</td><td class='r'>{num(r['base'])}</td>"
             f"<td class='r'>{num(r['exact'])}</td><td>{E(r['products'])}</td><td class='need'>{E(need(r))}</td></tr>")
h.append("</tbody></table>")
h.append("<div class='foot'>Частоты в месяц по Wordstat. Источники: лист «Число запросов» таблицы «План развития сайта» (базовая и точная) и выгрузка Wordstat по моющим пылесосам (только базовая). "
         "Полный план с доп. запросами, ссылками на статьи блога и комментариями: Luxhomme_plan-SEO-statej_2026-12.xlsx.</div></section>")
h.append("</body></html>")

src = os.path.join(DIR, "grafik.html")
assert "—" not in "".join(h), "длинное тире"
assert "LUXHOMM" not in "".join(h)
open(src, "w").write("".join(h))
pdf = os.path.join(DIR, "Luxhomme_grafik-SEO-statej_dekabr-2026.pdf")
js = f"""const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://{os.path.abspath(src)}'); await p.waitForTimeout(300);
await p.pdf({{ path: '{os.path.abspath(pdf)}', format: 'A4', landscape: true, printBackground: true, preferCSSPageSize: true }});
await b.close(); }})();"""
subprocess.run(["node", "-e", js], check=True)
print(pdf)
