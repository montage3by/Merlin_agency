"""Классификация поисковых запросов кампаний на сайт по намерению (17.11–02.12). usage: python3 -I classify.py"""
import csv, re, collections, json
num = lambda x: float(x) if x not in ("--", "") else 0.0
INFO_HARD = re.compile(r"инструкц|руководств|как (пользоват|включ|собрат|разобрат|почист|чистит|мыть|работает|подключ|готов|приготов|настро|выбрат|сделат)|"
                       r"своими руками|рецепт|ремонт|не работ|не включ|ошибк|видео|схема|форум|что такое|почему|зачем|можно ли|для чего|принцип|"
                       r"вред|польз|противопоказ|сколько (раз|минут|калор|времени)|упражнен|как правильно|чем отлича|в чем разниц|разница|отличие|плюсы и минусы")
INFO_SOFT = re.compile(r"(?<![а-я])(как|какой|какая|какое|какие|какую|лучш\w*|рейтинг|топ|обзор\w*|отзыв\w*|сравн\w*|или|выбор|выбрать|советы|что лучше|чей|что за)(?![а-я])")
COMM = re.compile(r"купит|цена|цены|стоимост|заказ|доставк|магазин|скидк|акци|недорог|дешев|распродаж|промокод|в наличии|официальн|каталог|сайт|интернет|москв|казан|спб|петербург")
BRAND = re.compile(r"lux|люкс|лакс|лухом|люхом")


SHOPS = re.compile(r"м\s?видео|мвидео|эльдорадо|днс|dns|ситилинк|ozon|озон|wildberries|вайлдб|валдбер|мегамаркет|яндекс маркет|авито")


def cls(q):
    if SHOPS.search(q): return "Чужие магазины и маркетплейсы"
    if INFO_HARD.search(q): return "Информационный: инструкции, как, ремонт, рецепты"
    if COMM.search(q): return "Коммерческий: купить, цена, магазин, сайт"
    if INFO_SOFT.search(q): return "Выбор и сравнение: какой, лучший, отзывы, рейтинг"
    return "Прочие: товар, модель или бренд без уточнения"


rows = list(csv.DictReader(open("queries_2026-11-17_12-02.tsv", encoding="utf-8"), delimiter="\t"))
camp = {"716382798": "Бренд ЧП 17–20.11", "716479084": "Товарка за клики 19–24.11", "716703308": "Бренд широкие с 25.11",
        "716703431": "Товарная за заказы с 25.11", "716705252": "Ретаргетинг", "716887296": "РСЯ"}
A = collections.defaultdict(collections.Counter)
Q = collections.defaultdict(collections.Counter)
for r in rows:
    q = r["Query"].lower(); c = cls(q); k = camp.get(r["CampaignId"], r["CampaignId"])
    for key in ((k, c), (k, "ИТОГО"), ("ВСЕ", c)):
        a = A[key]; a["показы"] += int(r["Impressions"]); a["клики"] += int(r["Clicks"]); a["расход"] += num(r["Cost"])
        a["заказы"] += num(r["Conversions_570909880_AUTO"]); a["корзины"] += num(r["Conversions_577003156_AUTO"]); a["запросов"] += 1
    if c.startswith("Информационный") or c.startswith("Выбор"):
        x = Q[(k, q, c)]; x["клики"] += int(r["Clicks"]); x["расход"] += num(r["Cost"]); x["заказы"] += num(r["Conversions_570909880_AUTO"])
for k in sorted(A):
    v = A[k]; print(k, {a: round(b, 2) for a, b in v.items()})
print("\nТоп информационных по кликам:")
for (k, q, c), v in sorted(Q.items(), key=lambda x: -x[1]["клики"])[:40]:
    print(f"  {v['клики']:3d} кл {v['расход']:8.2f} ₽ {v['заказы']:.0f} зак | {k} | {c[:14]} | {q}")
json.dump({f"{k[0]}|{k[1]}": dict(v) for k, v in A.items()}, open("summary.json", "w"), ensure_ascii=False, indent=1)
