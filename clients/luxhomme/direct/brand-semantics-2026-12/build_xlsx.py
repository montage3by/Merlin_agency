"""Семантика брендовых запросов Luxhommè в xlsx для Google Таблиц.
Источники: direct_brand_queries.tsv (pull_queries.py, Директ 01.08–02.12), gsc_queries_2026-08-26_11-25.json (Search Console),
Вебмастер 19.08–06.10 (топ запросов из ../../seo/webmaster-audit-2026-11-19.md), brand_keywords.json (фразы кампании 716703308).
usage: python3 -I build_xlsx.py  ->  Luxhomme_brendovaya-semantika_2026-12.xlsx"""
import csv, json, re, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

norm = lambda s: re.sub(r"\s+", " ", s.lower().replace("ё", "е").replace("è", "e").replace("é", "e")).strip()
NAME = re.compile(r"(?<![а-яa-z])(lux\s?e?\s?hom+e?|luxhom\w*|luxehom\w*|люкс\s?х[оа]у?м\w*|люксхом\w*|лухом\w*|люхом\w*|лакс\s?хом\w*)(?![а-яa-z])")
MODEL = re.compile(r"(?<![а-яa-z])(air\s?chef|aerlyn|cleneo|aqvion|eco\s?steam|air\s?stea?m|caffio|crema\s?x|coffee\s?maker classic|u\s?fit|u\s?clean|sc[\s-]?100|steamly)(?![а-яa-z])")
OTHER = re.compile(r"steba|brevona|zf8\d\d|xiaomi|electrolux|электролюкс|dreame|tefal|philips|redmond|редмонд|polaris|kitfort|китфорт|delonghi|делонги|nespresso|evoteq|galaxy|галакси|karcher|керхер|bissell|vitek|витек|scishare|garlyn|deerma|wishmaster|luxmon|люксембург|люксвелл|luxon|orvelon|onkofe|ecosteampro\.fr|al[\s-]?ko|леон|чита|шилова|мега техник|стим люкс")
PROD = [("Аэрогрили", r"аэрогрил|аэрофрит|air\s?chef|мультипеч|аэрогр"), ("Кофемашины", r"кофемаш|кофевар|coffee|cof+e+\s?maker|caffio|crema|капсул|кофе|classic|4 в 1|nespresso|dolce"),
        ("Паровые швабры", r"швабр|пароочист|парооч|паров|eco\s?steam|air\s?stea?m|sc[\s-]?100|steamly|отпарив|7 в 1|1[45]00\s?вт|shvpar|steam"), ("Пылесосы", r"пылесос|cleneo|aqvion|aerlyn|cleaner|vac"),
        ("Виброплатформы", r"вибро|u\s?fit|тренаж"), ("Робот для окон", r"окон|окна|стеклоочист|мойщик|u\s?clean")]
GROUPS = [("Мусор и чужие бренды", None),
          ("Инструкции и сервис", r"инструкц|как |подключ|ошибк|ремонт|сервис|гарант|запчаст|насадк|фильтр|не работ|не включ|разобрат|собрат|режим|почему|мануал|manual"),
          ("Отзывы и о бренде", r"отзыв|обзор|что за|чей|производ|страна|фирм|бренд|рейтинг|сравн| или |лучш|хорош|стоит ли|откуда"),
          ("Бренд + маркетплейс или магазин", r"ozon|озон|(?<![а-яa-z])wb(?![а-яa-z])|wildberries|вайлдб|валдбер|вб |маркет|мвидео|м видео|эльдорадо|золот|магнит|мегамаркет|днс|dns|авито|летуаль|lamoda"),
          ("Промокод и скидки", r"промокод|скидк|акци|распродаж|черн\w* пятниц|купон|бонус"),
          ("Бренд + сайт и покупка", r"официальн|сайт|магазин|интернет|каталог|купить|цена|цены|стоимост|заказ|доставк|store|москв|казан|спб|адрес|телефон|контакт")]
REC = {"Мусор и чужие бренды": "Минус-слово в брендовую кампанию",
       "Инструкции и сервис": "Директ: не покупать (минус-слова «инструкция», «как»). SEO: HTML-инструкция на странице товара",
       "Отзывы и о бренде": "Директ: группа «Бренд», объявление про гарантию и отзывы. SEO: «О бренде», отзывы на карточках",
       "Бренд + маркетплейс или магазин": "Директ: показывать с причиной купить на сайте (бонусы, NEWYEAR20). Решить с клиентом",
       "Промокод и скидки": "Директ: группа «Бренд», в объявлении промокод NEWYEAR20",
       "Бренд + сайт и покупка": "Директ: группа «Бренд», 100% показов, ссылка на главную или каталог",
       "Бренд + товар или модель": "Директ: группа товара, ссылка на карточку или категорию. SEO: title карточки с брендом",
       "Чистый бренд": "Директ: группа «Бренд», 100% показов",
       "Модель без бренда": "Директ: группа товара. SEO: модель в title и H1 карточки",
       "Бренд + прочее": "Проверить вручную: неполный или неясный запрос с брендом",
       "Без бренда (из брендовой кампании)": "Проверить: показ по автотаргетингу. Если не про наш товар, в минус"}


def classify(q):
    has_name, has_model = bool(NAME.search(q)), bool(MODEL.search(q))
    prod = next((p for p, rx in PROD if re.search(rx, q)), "")
    if (OTHER.search(q) and not has_name) or not (has_name or has_model):
        g = "Мусор и чужие бренды" if (OTHER.search(q) or not prod) else "Без бренда (из брендовой кампании)"
        return g, prod, has_name, has_model
    for g, rx in GROUPS[1:]:
        if re.search(rx, q):
            return g, prod, has_name, has_model
    if prod or has_model:
        return ("Бренд + товар или модель" if has_name else "Модель без бренда"), prod, has_name, has_model
    rest = NAME.sub("", q).strip(" -.,")
    return ("Чистый бренд" if not rest else "Бренд + прочее"), prod, has_name, has_model


# --- сбор
data = collections.defaultdict(lambda: collections.defaultdict(float))
camps = collections.defaultdict(set)
for r in csv.DictReader(open("direct_brand_queries.tsv", encoding="utf-8"), delimiter="\t"):
    q = norm(r["Query"]); d = data[q]
    d["d_show"] += int(r["Impressions"]); d["d_click"] += int(r["Clicks"]); d["d_cost"] += float(r["Cost"] or 0)
    d["d_conv"] += float(r["Conversions"]) if r["Conversions"] not in ("--", "") else 0
    d["d_brandcamp"] += 1 if ("бренд" in r["CampaignName"].lower() or "brand" in r["CampaignName"].lower()) else 0
    camps[q].add(r["CampaignName"].strip())
gsc = json.load(open("gsc_queries_2026-08-26_11-25.json"))["values"][1:]
for row in gsc:
    q = norm(row[0])
    if NAME.search(q) or MODEL.search(q) or q in data:
        d = data[q]; d["g_click"] += float(row[1]); d["g_show"] += float(row[2]); d["g_pos"] = float(row[4])
WM = [("luxhomme что за бренд", 341, 28, 3.29), ("luxhomme", 224, 72, 1.73), ("luxhomme официальный сайт", 208, 82, 2.26), ("аэрогриль luxhomme", 138, 6, 3.4),
      ("кофемашина капсульная nespresso luxhomme 4 в 1", 124, 8, 6.87), ("паровая швабра luxhomme", 98, 5, 4.27), ("люксхом", 66, 29, 1.63), ("luxhome", 60, 27, 1.5),
      ("паровая швабра luxhomme sc-100 max", 61, 0, 6.49), ("аэрогриль luxhome air chef 5.5l отзывы", 47, 0, 9.17)]
for q, s, c, p in WM:
    d = data[norm(q)]; d["w_show"], d["w_click"], d["w_pos"] = s, c, p
kws = json.load(open("brand_keywords.json"))
phr = [(k["Group"], norm(re.sub(r"[!+\"\[\]]", "", k["Keyword"]))) for k in kws if not k["Keyword"].startswith("---")]
stem = lambda w: w[:5]


def covered(q):
    qs = {stem(w) for w in q.split()}
    for g, p in phr:
        if all(stem(w) in qs for w in p.split()):
            return f"{g}: {p}"
    return ""


# --- книга
wb = Workbook(); ws = wb.active; ws.title = "Семантика бренда"
H = ["Запрос", "Группа", "Товар", "Есть название бренда", "Яндекс органика: показы (Вебмастер 19.08–06.10)", "Яндекс органика: клики", "Яндекс органика: позиция",
     "Google: показы (26.08–25.11)", "Google: клики", "Google: позиция", "Директ: показы рекламы (01.08–02.12)", "Директ: клики", "Директ: расход с НДС, ₽",
     "Директ: заказы (цель 570909880)", "Сумма показов во всех источниках", "Фраза в брендовой кампании", "Кампании Директа, где был показ", "Рекомендация"]
ws.append(H)
rows, junk = [], []
for q, d in data.items():
    g, prod, has_name, has_model = classify(q)
    tot = d["w_show"] + d["g_show"] + d["d_show"]
    row = [q, g, prod, "да" if has_name else "нет", d["w_show"] or None, d["w_click"] or None, d["w_pos"] or None,
           d["g_show"] or None, d["g_click"] or None, d["g_pos"] or None, d["d_show"] or None, d["d_click"] or None,
           round(d["d_cost"], 2) or None, d["d_conv"] or None, tot, "", "; ".join(sorted(camps[q]))[:250], REC.get(g, "")]
    if g in ("Мусор и чужие бренды", "Без бренда (из брендовой кампании)"):
        if d["d_brandcamp"] and d["d_click"] >= 1:
            junk.append(row)
        continue
    row[15] = covered(q) or "нет, ловит автотаргетинг"
    rows.append(row)
order = [g for g, _ in GROUPS] + ["Чистый бренд", "Бренд + товар или модель", "Модель без бренда", "Без бренда (из брендовой кампании)"]
pri = {g: i for i, g in enumerate(["Чистый бренд", "Бренд + сайт и покупка", "Промокод и скидки", "Бренд + товар или модель", "Модель без бренда", "Бренд + прочее",
                                    "Отзывы и о бренде", "Бренд + маркетплейс или магазин", "Инструкции и сервис", "Без бренда (из брендовой кампании)", "Мусор и чужие бренды"])}
rows.sort(key=lambda r: (pri.get(r[1], 99), r[2], -r[14]))
for r in rows:
    ws.append(r)

# итоги по группам
ws2 = wb.create_sheet("Итоги по группам")
ws2.append(["Группа", "Запросов", "Показы Вебмастер", "Показы Google", "Клики Google", "Показы Директ", "Клики Директ", "Расход Директ, ₽", "Заказы Директ", "Рекомендация"])
agg = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0.0, 0])
for r in rows:
    a = agg[r[1]]; a[0] += 1; a[1] += r[4] or 0; a[2] += r[7] or 0; a[3] += r[8] or 0; a[4] += r[10] or 0; a[5] += r[11] or 0; a[6] += r[12] or 0; a[7] += r[13] or 0
for g in sorted(agg, key=lambda g: pri.get(g, 99)):
    a = agg[g]; ws2.append([g] + a[:6] + [round(a[6], 2), a[7], REC.get(g, "")])

# запросы без бренда из брендовых кампаний (для минус-слов)
ws3 = wb.create_sheet("Без бренда (для минус-слов)")
ws3.append(["Запрос", "Группа", "Товар", "Показы Директ", "Клики Директ", "Расход Директ, ₽", "Заказы Директ", "Кампании", "Чужой бренд или мусорное слово"])
junk.sort(key=lambda r: -(r[12] or 0))
for r in junk[:1500]:
    m = OTHER.search(r[0])
    ws3.append([r[0], r[1], r[2], r[10], r[11], r[12], r[13], r[16], m.group(0) if m else ""])
ws6 = wb.create_sheet("Минус-слова")
ws6.append(["Слово", "Запросов с кликами", "Клики Директ", "Расход Директ, ₽"])
mw = collections.defaultdict(lambda: [0, 0, 0.0])
for r in junk:
    for m in set(x.group(0) for x in OTHER.finditer(r[0])):
        a = mw[m]; a[0] += 1; a[1] += r[11] or 0; a[2] += r[12] or 0
for k, a in sorted(mw.items(), key=lambda x: -x[1][2]):
    ws6.append([k, a[0], a[1], round(a[2], 2)])
# фразы кампании
ws4 = wb.create_sheet("Фразы кампании 716703308")
ws4.append(["Группа", "Фраза", "Статус"])
for k in kws:
    ws4.append([k["Group"], k["Keyword"], k["ServingStatus"]])

ws5 = wb.create_sheet("Источники")
for line in [["Источник", "Период", "Что это"],
             ["Яндекс Вебмастер", "19.08–06.10.2026", "Топ запросов из аудита 19.11 (seo/webmaster-audit-2026-11-19.md), после 06.10 данные Вебмастера заморожены сбоем Яндекса. Только 10 брендовых запросов из топа."],
             ["Google Search Console", "26.08–25.11.2026", "Выгрузка «Queries» (1 000 запросов) от 27.11, брендовые и модели."],
             ["Яндекс Директ", "01.08–02.12.2026", "Отчёт по поисковым запросам (Reports API): брендовые запросы из всех кампаний и все запросы брендовых кампаний. Показы рекламы, а не частотность."],
             ["Фразы кампании", "02.12.2026", "Ключевые фразы ЕПК «Бренд широкие» 716703308."],
             ["Нет в файле", "", "Частотность Wordstat: API Wordstat недоступен из окружения. Её можно добавить вручную в отдельный столбец."],
             ["Группы", "", "Классификация по словам в запросе, автоматически. Спорные строки проверить вручную."],
             ["Без бренда", "", "Старые брендовые кампании (714637078, 713806605, 714159553 и др., август–сентябрь) показывались по общим запросам через автотаргетинг. Такие запросы вынесены на отдельный лист: только с кликами, топ-1500 по расходу."]]:
    ws5.append(line)

for sh in wb.worksheets:
    for c in sh[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="EDE7DC"); c.alignment = Alignment(wrap_text=True, vertical="top")
    sh.freeze_panes = "A2"; sh.auto_filter.ref = sh.dimensions
    for i, col in enumerate(sh.columns, 1):
        L = max(len(str(c.value or "")) for c in col)
        sh.column_dimensions[get_column_letter(i)].width = min(max(12, L * 0.9), 60)
ws.column_dimensions["A"].width = 55
wb.save("Luxhomme_brendovaya-semantika_2026-12.xlsx")
print("брендовых запросов", len(rows), "| без бренда с кликами из брендовых кампаний", len(junk)); [print(" ", g, a[0], "показы Д", a[4], "клики Д", a[5]) for g, a in sorted(agg.items(), key=lambda x: pri.get(x[0], 99))]
