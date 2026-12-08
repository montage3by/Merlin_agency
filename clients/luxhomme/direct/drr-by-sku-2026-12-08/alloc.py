"""ДРР по артикулам в таблице «Статистика Luxhomme - Digital ADS» (08.12).
Расход кампании раскладывается по товарам:
- бренд 716703308: по группам объявлений (категории); группа «Бренд» (каталог) и бренд ЧП 716382798 общие;
- ретаргетинг 716705252: по объявлениям (Href: товар, категория или каталог), оплата за конверсии списывается на объявление;
- товарная: фид 716703431 по страницам входа визитов Метрики с utm этой кампании; товарная за клики 716479084 общая (входы на главную и каталог);
- РСЯ 716887296 общая.
Категорийный расход делится между строками артикулов этой категории по выручке, общий между всеми строками блока по выручке.
Доли по Директу (Reports API, с НДС, 17.11–06.12) масштабируются к расходу кампании в строке таблицы. Расход на товары без строк в блоке не попадает в артикулы."""
import json
from collections import defaultdict

CAT = {"coffee": {"COFMASHCAP4V1", "COFMASHROZH", "COFMASHPOMOL"}, "aero": {"AEROGRIL55L2", "AEROGRIL2CHASHI"},
       "wash": {"VACCLWASH", "VACCLCOMPACT"}, "aerlyn": {"VACCLDRY"}, "mops": {"SHVPAREKCHB", "SHVPAR7V1CH"},
       "vibro": {"VIPLATB", "VIPLATEL2D", "VPLAT3D"}, "robot": {"ROBOTOKONKVADR"}}
SLUG = {"airgrill-dual-pro": "AEROGRIL2CHASHI", "airgrill": "AEROGRIL55L2", "cremax": "COFMASHPOMOL", "coffee": "COFMASHCAP4V1",
        "caffio-professional": "COFMASHROZH", "vertikalnyj-moyushhij-pylesos-aqvion-pro": "VACCLWASH",
        "kompaktnyj-moyushhij-pylesos-cleneo-pro": "VACCLCOMPACT", "vertikalnyj-suhoj-pylesos-aerlyn": "VACCLDRY",
        "ecosteam-pro": "SHVPAREKCHB", "sc-100": "SHVPAR7V1CH", "window": "ROBOTOKONKVADR", "ufit-2d": "VIPLATB",
        "ufit-2d-ems": "VIPLATEL2D", "vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg": "VPLAT3D"}

# бренд 716703308, расход по группам и дням (Reports API, с НДС)
G = ["gen", "mops", "wash", "aerlyn", "coffee", "vibro", "robot", "aero"]
BR = {  # дата: {группа: расход}
    "11-25": {"gen": 293.59 + 10.38},
    "11-26": {"gen": 195.99 + 70.59, "mops": 54.31, "wash": 44.41, "aerlyn": 30.67, "coffee": 76.87, "aero": 63.15},
    "11-27": {"gen": 57.98 + 9.31, "mops": 23.33, "wash": 19.53, "aerlyn": 50.88, "coffee": 100.66, "aero": 78.74},
    "11-28": {"gen": 189.11 + 1.18, "mops": 82.40, "aerlyn": 57.24, "coffee": 47.16, "vibro": 10.22, "aero": 7.16},
    "11-29": {"gen": 165.79 + 85.46, "mops": 138.11, "wash": 16.91, "aerlyn": 152.71, "coffee": 44.93, "vibro": 24.83, "robot": 35.42, "aero": 54.76},
    "11-30": {"gen": 107.12 + 75.06, "mops": 218.79, "wash": 25.15, "aerlyn": 24.01, "coffee": 47.91, "vibro": 25.61, "robot": 28.00, "aero": 257.33},
    "12-01": {"gen": 187.32 + 41.40, "mops": 51.39, "wash": 59.86, "aerlyn": 28.20, "coffee": 108.74, "aero": 43.21},
    "12-02": {"gen": 137.82 + 99.23, "mops": 31.15, "wash": 111.01, "aerlyn": 18.51, "coffee": 25.64, "robot": 63.79, "aero": 238.80},
    "12-03": {"gen": 148.28 + 115.18, "wash": 132.04, "coffee": 193.63, "vibro": 7.72, "robot": 44.88, "aero": 49.62},
    "12-04": {"gen": 168.45 + 110.34, "mops": 15.15, "wash": 46.20, "aerlyn": 6.20, "coffee": 67.13, "vibro": 112.59, "aero": 70.48},
    "12-05": {"gen": 52.97 + 84.34, "mops": 106.83, "wash": 65.49, "aerlyn": 5.61, "vibro": 61.43, "aero": 18.72},
    "12-06": {"gen": 351.82 + 662.48, "aerlyn": 11.59, "coffee": 64.57, "vibro": 4.39, "aero": 8.75},
}
# ретаргетинг 716705252: ненулевые списания по объявлениям (оплата за конверсии)
RT = [("11-27", "p:AEROGRIL2CHASHI", 62.19), ("11-27", "coffee", 3506.28), ("11-28", "mops", 1023.09), ("11-29", "gen", 1188.52),
      ("12-02", "coffee", 5424.85), ("12-02", "gen", 4759.95), ("12-02", "p:VACCLDRY", 1212.19), ("12-03", "coffee", 4242.28),
      ("12-03", "coffee", 122.00), ("12-03", "coffee", 12205.81), ("12-04", "coffee", 5424.80), ("12-05", "gen", 2052.33),
      ("12-06", "coffee", 5353.56)]
# фид 716703431: визиты Метрики по страницам входа (utm кампании)
FEED = {
    "nov": {"airgrill-dual-pro": 40, "cremax": 38, "airgrill": 36, "coffee": 30, "vertikalnyj-moyushhij-pylesos-aqvion-pro": 12,
            "caffio-professional": 10, "window": 10, "ecosteam-pro": 9, "sc-100": 7, "vertikalnyj-suhoj-pylesos-aerlyn": 7,
            "kompaktnyj-moyushhij-pylesos-cleneo-pro": 6, "ufit-2d": 5, "vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg": 3,
            "ufit-2d-ems": 1},
    "dec": {"caffio-professional": 52, "cremax": 25, "coffee": 24, "airgrill-dual-pro": 10, "vertikalnyj-suhoj-pylesos-aerlyn": 4,
            "ufit-2d": 3, "kompaktnyj-moyushhij-pylesos-cleneo-pro": 1, "/catalog": 1},
    "wk": {"caffio-professional": 55, "cremax": 32, "coffee": 31, "airgrill-dual-pro": 20, "airgrill": 6, "ufit-2d": 4,
           "vertikalnyj-moyushhij-pylesos-aqvion-pro": 4, "vertikalnyj-suhoj-pylesos-aerlyn": 5, "ecosteam-pro": 2,
           "kompaktnyj-moyushhij-pylesos-cleneo-pro": 3, "sc-100": 1, "ufit-2d-ems": 1, "window": 1, "/catalog": 1},
}
PER = {"nov": ("11-17", "11-30"), "dec": ("12-01", "12-06"), "wk": ("11-30", "12-06")}
inp = lambda d, per: PER[per][0] <= d <= PER[per][1]


def items_brand(per):
    agg = defaultdict(float)
    for d, g in BR.items():
        if inp(d, per):
            for k, v in g.items():
                agg[k] += v
    return [(k, v) for k, v in agg.items()]


def items_ret(per):
    agg = defaultdict(float)
    for d, k, v in RT:
        if inp(d, per):
            agg[k] += v
    return list(agg.items())


def items_feed(per):
    return [("gen" if s.startswith("/") else "p:" + SLUG[s], float(n)) for s, n in FEED[per].items()]


def scale(items, total):
    s = sum(v for _, v in items)
    return [(k, v * total / s) for k, v in items]


def alloc(items, rows):
    """rows: [(row, {sku}, revenue)] -> {row: spend}, unallocated"""
    out, lost = defaultdict(float), 0.0
    for k, v in items:
        if k == "gen":
            tgt = rows
        elif k.startswith("p:"):
            tgt = [r for r in rows if k[2:] in r[1]]
        else:
            tgt = [r for r in rows if r[1] & CAT[k]]
        rev = sum(r[2] for r in tgt)
        if not tgt:
            lost += v
            continue
        for r in tgt:
            out[r[0]] += v * r[2] / rev
    return out, lost


S = lambda *a: set(a)
BLOCKS = {
    "Общая статистика: ноябрь 17–30.11": {
        "sheet": "Общая статистика", "rev": "R", "drr": "S",
        "camps": [
            ("Бренд", 206, 14953.93, items_brand("nov") + [("gen", 11851.18)], [
                (207, S("COFMASHCAP4V1"), 39087), (208, S("VACCLCOMPACT"), 35736), (209, S("VACCLDRY"), 35656), (210, S("COFMASHROZH"), 25866),
                (211, S("VACCLWASH"), 13853), (212, S("AEROGRIL2CHASHI"), 10847), (213, S("VIPLATB"), 4333), (214, S("AEROGRIL55L2"), 4029)]),
            ("Товарная", 215, 47580.80, scale(items_feed("nov"), 27886.61) + [("gen", 19694.19)], [
                (216, S("AEROGRIL2CHASHI"), 48151), (217, S("COFMASHCAP4V1"), 15232), (218, S("COFMASHROZH"), 12933), (219, S("VACCLDRY"), 12375)]),
            ("Ретаргетинг", 220, 5780.09, items_ret("nov"), [
                (221, S("AEROGRIL2CHASHI", "COFMASHROZH"), 23740), (222, S("COFMASHROZH"), 11496), (223, S("AEROGRIL55L2"), 9064)]),
        ]},
    "Общая статистика: декабрь 01–06.12": {
        "sheet": "Общая статистика", "rev": "R", "drr": "S",
        "camps": [
            ("Бренд", 225, 4032.97, items_brand("dec"), [
                (226, S("COFMASHPOMOL"), 24512), (227, S("VACCLWASH"), 15390), (228, S("COFMASHROZH"), 14611), (229, S("AEROGRIL2CHASHI"), 13559),
                (230, S("COFMASHCAP4V1"), 6993)]),
            ("Товарная", 231, 18300.00, items_feed("dec"), [
                (232, S("COFMASHROZH"), 14611), (233, S("AEROGRIL2CHASHI"), 13199), (234, S("SHVPAREKCHB"), 3832)]),
            ("Ретаргетинг", 235, 38745.00, items_ret("dec"), [
                (236, S("COFMASHPOMOL"), 22233), (237, S("COFMASHROZH"), 13433), (238, S("SHVPAR7V1CH"), 11992)]),
        ]},
    "С разбивкой: неделя 30.11–06.12": {
        "sheet": "Общая статистика (с разбивкой)", "rev": "P", "drr": "Q",
        "camps": [
            ("Бренд", 171, 4841.94, items_brand("wk"), [
                (172, S("VACCLWASH"), 29243), (173, S("COFMASHROZH"), 27544), (174, S("COFMASHPOMOL"), 24512), (175, S("AEROGRIL2CHASHI"), 24406),
                (176, S("COFMASHCAP4V1"), 21568), (177, S("AEROGRIL55L2"), 4029)]),
            ("Товарная", 178, 24510.29, items_feed("wk"), [
                (179, S("AEROGRIL2CHASHI"), 25092), (180, S("COFMASHROZH"), 14611), (181, S("SHVPAREKCHB"), 3832)]),
            ("Ретаргетинг", 182, 41041.39, items_ret("wk"), [
                (183, S("COFMASHPOMOL"), 22233), (184, S("COFMASHROZH"), 13433), (185, S("SHVPAR7V1CH"), 11992)]),
        ]},
}
ALL_ROWS = [(190, S("COFMASHROZH"), 133001), (191, S("VACCLWASH"), 78179), (192, S("COFMASHPOMOL"), 74171), (193, S("AEROGRIL2CHASHI"), 73429),
            (194, S("VACCLCOMPACT"), 58984), (195, S("AEROGRIL55L2"), 34179), (196, S("COFMASHCAP4V1"), 29301), (197, S("SHVPAR7V1CH"), 11992),
            (198, S("SHVPAREKCHB"), 7963), (199, S("ROBOTOKONKVADR"), 7948), (200, S("VIPLATB"), 4195)]

result = {}
for name, b in BLOCKS.items():
    print("\n==", name)
    for camp, crow, total, items, rows in b["camps"]:
        items = scale(items, total)
        out, lost = alloc(items, rows)
        assert abs(sum(out.values()) + lost - total) < 0.01
        rev = sum(r[2] for r in rows)
        print(f"  {camp} (строка {crow}): расход {total:,.2f}, выручка {rev:,}, ДРР {total / rev * 100:.1f}% | на товары без заказов {lost:,.2f}")
        for r, sk, rv in rows:
            sp = out.get(r, 0.0)
            print(f"    {r} {'+'.join(sorted(sk)):30s} выручка {rv:>7,} расход {sp:>9,.2f} ДРР {sp / rv * 100:6.1f}%")
            result[(b["sheet"], r)] = (round(sp), b["rev"], b["drr"])

print("\n== С разбивкой: все оплаченные заказы сайта 30.11–06.12 (весь расход Директа)")
items = scale(items_brand("wk"), 4841.94) + scale(items_feed("wk"), 24510.29) + scale(items_ret("wk"), 41041.39) + [("gen", 1495.35)]
out, lost = alloc(items, ALL_ROWS)
tot = sum(v for _, v in items)
print(f"  расход {tot:,.2f}, не распределено {lost:,.2f}")
for r, sk, rv in ALL_ROWS:
    sp = out.get(r, 0.0)
    print(f"    {r} {'+'.join(sorted(sk)):30s} выручка {rv:>7,} расход {sp:>9,.2f} ДРР {sp / rv * 100:6.1f}%")
    result[("Общая статистика (с разбивкой)", r)] = (round(sp), "P", "Q")
json.dump({f"{k[0]}|{k[1]}": v for k, v in result.items()}, open(__file__.replace("alloc.py", "alloc.json"), "w"), ensure_ascii=False, indent=1)
