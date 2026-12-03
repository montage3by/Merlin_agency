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
          ("Бренд + аксессуары и запчасти", r"(?<!с )(?<!и )насадк|фильтр|запчаст|комплектующ|аккумулятор|сменн|щетк|салфетк|капсулы"),
          ("Бренд + маркетплейс или магазин", r"ozon|озон|(?<![а-яa-z])wb(?![а-яa-z])|wildberries|вайлдб|валдбер|вб |маркет|мвидео|м видео|эльдорадо|золот|магнит|мегамаркет|днс|dns|авито|летуаль|lamoda"),
          ("Промокод и скидки", r"промокод|скидк|акци|распродаж|черн\w* пятниц|купон|бонус"),
          ("Бренд + сайт и магазин", r"официальн|сайт|магазин|интернет|каталог|купить|цена|цены|стоимост|заказ|доставк|store|москв|казан|спб|адрес|телефон|контакт"),
          ("О бренде (навигационные)", r"бренд|фирм|отзыв|обзор|производ")]
REC = {"Мусор и чужие бренды": "Минус-слово в брендовую кампанию",
       "Бренд + аксессуары и запчасти": "Директ: группа товара, ссылка на карточку товара или аксессуара",
       "О бренде (навигационные)": "Директ: группа «Бренд», ссылка на главную. SEO: страница «О бренде»",
       "Бренд + маркетплейс или магазин": "Директ: показывать с причиной купить на сайте (бонусы, NEWYEAR20). Решить с клиентом",
       "Промокод и скидки": "Директ: группа «Бренд», в объявлении промокод NEWYEAR20",
       "Бренд + сайт и магазин": "Директ: группа «Бренд», 100% показов, ссылка на главную или каталог",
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
        if g == "Бренд + сайт и магазин" and (prod or has_model):
            continue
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
     "Директ: заказы (цель 570909880)", "Сумма показов во всех источниках", "Фраза в брендовой кампании", "Кампании Директа, где был показ", "Рекомендация",
     "Конверсионный (купить, цена, заказ, доставка, скидка, промокод)"]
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
COMP = re.compile(r"kitfort|китфорт|atvel|атвел|tornado|evote[qcg]|эвотек|demiand|elemen?t+ech|elantech|polaris|поларис|braucher|tefal|тефал|tuvio|тувио|philips|филипс|delong|делонг|xiaomi|сяоми|ксиаоми|k[aä]rcher|керхер|garlyn|гарлин|weissgauff|roborock|homiko|houseup|okami|norvin|samsung|самсунг|ergonova|millytoy|urbanfit|redmond|редмонд|dreame|steba|стеба|brevona|zf\d{3}|ag 6000|valben|askvell|haley|geozon|hebrew|hibrew|vista home|mojo|connel|galaxy|галакси|bork|dyson|tineco|bissell|vitek|scarlett|kyvol|cosori|moulinex|midea|centek|starwind|endever|rowenta|ровента|bosch|бош(?![а-я])|thomas|томас|kenwood|jura|saeco|krups|nivona|smeg|gorenje|hotpoint|deerma|lydsto|jimmy|vax|leifheit|vileda|lumme|gfgril|ninja|cuckoo|electrolux|электролюкс|sencor|braun|ecovacs|hobot|winbot|ozonbox")
# Информационные запросы (решение 03.12: из семантики бренда убираем информационные, конверсионные оставляем).
# Словари как в ../info-queries-2026-12/classify.py (INFO_HARD, INFO_SOFT, COMM), плюс вопросы о бренде и сервисе.
INFO_HARD = re.compile(r"инструкц|руководств|мануал|manual|как (пользоват|включ|собрат|разобрат|почист|чистит|мыть|работает|подключ|готов|приготов|настро|выбрат|сделат)|"
                       r"своими руками|рецепт|ремонт|не работ|не включ|не греет|ошибк|(?<!м )(?<!м)видео|схема|форум|что такое|почему|зачем|можно ли|для чего|принцип|"
                       r"вред|польз|противопоказ|сколько (раз|минут|калор|времени)|упражнен|как правильно|чем отлича|в чем разниц|разница|отличие|плюсы и минусы|"
                       r"сервисн|сервис(?![а-я])|служба забот|накип|удалени|разобрат|открыти|рычаг|частота|сранени|тушен|тущен")
INFO_SOFT = re.compile(r"(?<![а-я])(как|какой|какая|какое|какие|какую|лучш\w*|рейтинг|топ|обзор\w*|отзыв\w*|сравн\w*|или|выбор|выбрать|советы|что лучше|чей|чья|что за|"
                       r"производител\w*|производств\w*|производят|выпускает|принадлежит|страна|откуда|гаранти\w*|ли|ди|надежн\w*|оценка|что это|что знаете|хорош\w*|чье|чьё)(?![а-я])")
COMM = re.compile(r"купит|купл|цена|цены|стоимост|сколько стоит|заказ|доставк|магазин|скидк|промокод|акци|недорог|дешев|распродаж|в наличии|официальн|каталог|сайт|интернет|"
                  r"москв|казан|спб|петербург|рассрочк|кредит|купон|бонус|₽|руб(?![а-я])")
CONV = re.compile(r"купит|купл|цен[аыу]?(?![а-я])|стоимост|сколько стоит|заказ|доставк|недорог|дешев|скидк|промокод|акци[яи]|распродаж|рассрочк|кредит|в наличии|наличие|₽|руб(?![а-я])|в корзину|оптом|купон|бонус")
UNIQUE_MODEL = re.compile(r"aerlyn|cleneo|aqvion|caffio|cremax|crema\s?x|coffee\s?maker classic|eco\s?steam|air\s?stea?m|sc[\s-]?100\s?max|steamly|air\s?chef dual|airchef\s?dual|uclean max|air\s?chef 5[\s.,]?5|5[\s.,]5\s?(л|литр)\w* airchef")


def exclude(q, g):
    if re.search(r"https?|www|utm|ysclid|uploads|\.ru/|\.store/", q):
        return "Не запрос: вставленная ссылка"
    if COMP.search(q):
        return "Чужой бренд или сравнение с конкурентом"
    if g == "Модель без бренда" and not UNIQUE_MODEL.search(q):
        return "Модель без бренда: название есть и у других производителей (AirChef, uFit, SC 100, uClean)"
    if INFO_HARD.search(q):
        return "Информационный: инструкция, как пользоваться, ремонт, сервис, видео"
    if INFO_SOFT.search(q) and not COMM.search(q):
        return "Информационный: отзывы, обзор, сравнение, что за бренд, производитель, гарантия"
    return None


kept, removed = [], []
for r in rows:
    r.append("да" if CONV.search(r[0]) else "")
    why = exclude(r[0], r[1])
    (removed if why else kept).append(r + [why] if why else r)
rows = kept
order = [g for g, _ in GROUPS] + ["Чистый бренд", "Бренд + товар или модель", "Модель без бренда", "Без бренда (из брендовой кампании)"]
pri = {g: i for i, g in enumerate(["Чистый бренд", "Бренд + сайт и магазин", "Промокод и скидки", "Бренд + товар или модель", "Модель без бренда", "Бренд + прочее",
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

# убрано из семантики (для проверки)
ws3 = wb.create_sheet("Убрано")
ws3.append(["Запрос", "Группа", "Причина", "Показы Google", "Показы Директ", "Клики Директ", "Расход Директ, ₽", "Заказы Директ"])
for r in sorted(removed, key=lambda r: (r[-1], -(r[14] or 0))):
    ws3.append([r[0], r[1], r[-1], r[7], r[10], r[11], r[12], r[13]])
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
             ["Убрано 03.12", "", "Чужие бренды и сравнения с конкурентами; модели без бренда с названием, которое есть у других производителей; вставленные ссылки; информационные запросы: инструкции, как пользоваться, ремонт, сервис, видео, отзывы, обзоры, сравнения, «что за бренд», производитель, гарантия (если в запросе нет «купить», «цена», «магазин» и т. п.). Конверсионные запросы оставлены и отмечены в последнем столбце. Список убранного с причинами на листе «Убрано»."]]:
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
print("оставлено", len(rows), "| убрано", len(removed), collections.Counter(r[-1][:40] for r in removed)); [print(" ", g, a[0], "показы Д", a[4], "клики Д", a[5]) for g, a in sorted(agg.items(), key=lambda x: pri.get(x[0], 99))]
