"""ДРР по артикулам, неделя 07–13.12.2026 (метод как 08.12, см. ../drr-by-sku-2026-12-08/alloc.py).
Расход Директа с НДС по отчету 14.12 (днем, после дописанных списаний ретаргетинга за 12 и 13.12):
- бренд 716703308: по группам объявлений (ADGROUP_PERFORMANCE_REPORT 07–13.12); группа «Бренд» (каталог) общая;
- бренд Caffio и CremaX 717226651: группа Caffio Professional -> COFMASHROZH;
- товарная 716703431: 07.12 (старый фид на 6 SKU) по страницам входа визитов Метрики 07.12, 08–13.12 по входам 08–13.12 (utm lux_feed);
- ретаргетинг 716705252: по объявлениям (Href: товар, категория, каталог);
- РСЯ Новый год 716887296: общая.
Категорийный расход делится между строками этой категории по выручке, общий между всеми строками блока по выручке.
Расход на товары без строк в блоке в артикулы не попадает. Медийка Ozon: по артикулу в названии кампании, выгрузки 07–13.12.
15.12: заказы сайта перепроверены, оплачен еще 1 заказ CremaX на 23 312 ₽ без метки Директа (строка 224: 8 заказов, 202 823 ₽).
Добавлен блок «Все каналы по товарам»: весь расход Директа разложен по доходу заказов с меткой Директа (как «Сайт целиком»),
расход бренда на Aerlyn, виброплатформы и робот (заказов из Директа нет) отнесен на эти товары, плюс медийка Ozon по артикулу."""
import json, openpyxl, os
from collections import defaultdict
CAT = {"coffee": {"COFMASHCAP4V1", "COFMASHROZH", "COFMASHPOMOL"}, "aero": {"AEROGRIL55L2", "AEROGRIL2CHASHI"},
       "wash": {"VACCLWASH", "VACCLCOMPACT"}, "aerlyn": {"VACCLDRY"}, "mops": {"SHVPAREKCHB2", "SHVPAR7V1CH", "SHVPAR3D"},
       "vibro": {"VIPLATB"}, "robot": {"ROBOTOKONKVADR"}}
SLUG = {"airgrill-dual-pro": "AEROGRIL2CHASHI", "cremax": "COFMASHPOMOL", "caffio-professional": "COFMASHROZH", "coffee": "COFMASHCAP4V1",
        "kompaktnyj-moyushhij-pylesos-cleneo-pro": "VACCLCOMPACT"}
BRAND = [("gen", 8997.59), ("mops", 174.39), ("wash", 234.83), ("aerlyn", 73.46), ("coffee", 819.88), ("aero", 918.14), ("vibro", 544.09), ("robot", 862.12)]
CAFFIO = [("p:COFMASHROZH", 566.49)]
def feed(visits, total):
    s = sum(visits.values()); return [("p:" + SLUG[k], total * v / s) for k, v in visits.items()]
FEED = feed({"caffio-professional": 11, "cremax": 7, "airgrill-dual-pro": 6, "coffee": 2, "kompaktnyj-moyushhij-pylesos-cleneo-pro": 2}, 19886.00) + \
       feed({"airgrill-dual-pro": 17, "cremax": 10, "caffio-professional": 8, "coffee": 2}, 4392.00)
RET = [("p:AEROGRIL2CHASHI", 2295.94), ("gen", 4282.88), ("coffee", 2135.00), ("coffee", 2135.00)]
RSYA = [("gen", 420.95)]

def alloc(items, rows):
    out, lost = defaultdict(float), 0.0
    for k, v in items:
        tgt = rows if k == "gen" else [r for r in rows if (k[2:] in r[1] if k.startswith("p:") else r[1] & CAT[k])]
        rev = sum(r[2] for r in tgt)
        if not tgt: lost += v; continue
        for r in tgt: out[r[0]] += v * r[2] / rev
    return out, lost

S = lambda *a: set(a)
BLOCKS = [
    ("Бренд", 202, BRAND, [(203, S("COFMASHROZH"), 43871), (204, S("COFMASHPOMOL"), 21812), (205, S("AEROGRIL2CHASHI"), 21028), (206, S("VACCLCOMPACT"), 14126),
                           (207, S("COFMASHCAP4V1"), 13318), (208, S("SHVPAR7V1CH"), 11769), (209, S("SHVPAREKCHB2"), 4712), (210, S("AEROGRIL55L2"), 4165)]),
    ("Товарная", 211, FEED, [(212, S("AEROGRIL2CHASHI"), 24978), (213, S("COFMASHROZH"), 14877), (214, S("COFMASHCAP4V1"), 7233), (215, S("AEROGRIL55L2"), 3910)]),
    ("Caffio и CremaX", 218, CAFFIO, [(219, S("COFMASHROZH"), 14877)]),
]
SITE = [(223, S("COFMASHROZH"), 207440), (224, S("COFMASHPOMOL"), 202823), (225, S("AEROGRIL2CHASHI"), 95328), (226, S("COFMASHCAP4V1"), 74541),
        (227, S("SHVPAR7V1CH"), 47565), (228, S("VACCLDRY"), 44083), (229, S("VACCLWASH"), 30398), (230, S("AEROGRIL55L2"), 29040),
        (231, S("VACCLCOMPACT"), 25614), (232, S("ROBOTOKONKVADR"), 8600), (233, S("SHVPAREKCHB2"), 4712)]
res = {}
for name, crow, items, rows in BLOCKS:
    out, lost = alloc(items, rows); tot = sum(v for _, v in items)
    print(f"== {name} (строка {crow}): расход {tot:,.2f}, на товары без строк {lost:,.2f}")
    for r, sk, rv in rows:
        sp = out.get(r, 0.0); res[r] = round(sp, 2); print(f"   {r} {'+'.join(sk):18s} выручка {rv:>8,} расход {sp:>10,.2f} ДРР {sp/rv*100:6.2f}%")
allitems = BRAND + CAFFIO + FEED + RET + RSYA
out, lost = alloc(allitems, SITE); tot = sum(v for _, v in allitems)
print(f"== Сайт целиком: расход Директа {tot:,.2f}, не распределено {lost:,.2f}")
for r, sk, rv in SITE:
    sp = out.get(r, 0.0); res[r] = round(sp, 2); print(f"   {r} {'+'.join(sk):18s} выручка {rv:>8,} расход {sp:>10,.2f} ДРР {sp/rv*100:6.2f}%")
# медийка Ozon по артикулам
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "ozon-media", "stat-2026-12-07", "raw")
oz = defaultdict(lambda: [0, 0, 0.0, 0, 0.0, 0])
for f in sorted(os.listdir(RAW)):
    ws = openpyxl.load_workbook(os.path.join(RAW, f), data_only=True).active
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if not r or not r[0]: continue
        a = oz[r[1].split()[0]]; a[0] += r[7]; a[1] += r[8]; a[2] += float(r[12]); a[3] += r[13] + r[14]; a[4] += float(r[15]) + float(r[16]); a[5] += 1
print("== Медийка Ozon по артикулам (показы, клики, расход, заказы, продажи, кампаний)")
for k, a in sorted(oz.items(), key=lambda t: -t[1][2]):
    print(f"   {k:16s} {a[0]:>7} {a[1]:>5} {a[2]:>10,.2f} {a[3]:>3} {a[4]:>9,.0f} {a[5]:>2}  ДРР {a[2]/a[4]*100:.2f}%" if a[4] else f"   {k:16s} {a[0]:>7} {a[1]:>5} {a[2]:>10,.2f} {a[3]:>3} {a[4]:>9,.0f} {a[5]:>2}  нет продаж")
# все каналы по товарам: Директ (доход по метке) + медийка Ozon
DREV = [(1, S("COFMASHROZH"), 73625), (2, S("COFMASHPOMOL"), 21812), (3, S("COFMASHCAP4V1"), 20551), (4, S("AEROGRIL2CHASHI"), 46006),
        (5, S("AEROGRIL55L2"), 8075), (6, S("VACCLCOMPACT"), 14126), (7, S("SHVPAR7V1CH"), 11769), (8, S("SHVPAREKCHB2"), 4712)]
dout, dlost = alloc(allitems, DREV)
NOREV = {"VACCLDRY": 73.46, "VIPLATB": 544.09, "ROBOTOKONKVADR": 862.12}
assert abs(dlost - sum(NOREV.values())) < 0.01, dlost
DN = {"COFMASHROZH": 5, "COFMASHPOMOL": 1, "COFMASHCAP4V1": 3, "AEROGRIL2CHASHI": 4, "AEROGRIL55L2": 2, "VACCLCOMPACT": 1, "SHVPAR7V1CH": 2, "SHVPAREKCHB2": 1}
OZMAP = {"AEROGRIL55L": "AEROGRIL55L2", "SHVPAREKCHB": "SHVPAREKCHB2", "VIPLATB2": "VIPLATB"}
ozp = defaultdict(lambda: [0.0, 0, 0.0])
for k, a in oz.items():
    t = ozp[OZMAP.get(k, k)]; t[0] += a[2]; t[1] += a[3]; t[2] += a[4]
allch = {}
for r, sk, rv in DREV:
    k = next(iter(sk)); allch[k] = {"d_sp": round(dout.get(r, 0.0), 2), "d_n": DN[k], "d_p": rv}
for k, v in NOREV.items(): allch[k] = {"d_sp": v, "d_n": 0, "d_p": 0}
for k, (sp, n, pv) in ozp.items():
    allch.setdefault(k, {"d_sp": 0.0, "d_n": 0, "d_p": 0}).update({"o_sp": round(sp, 2), "o_n": n, "o_p": round(pv)})
print("== Все каналы по товарам: Директ (расход, заказы, доход) + Ozon (расход, заказы, продажи), ДРР")
for k, v in sorted(allch.items(), key=lambda t: -(t[1]["d_sp"] + t[1].get("o_sp", 0))):
    sp = v["d_sp"] + v.get("o_sp", 0); pv = v["d_p"] + v.get("o_p", 0)
    print(f"   {k:16s} Д {v['d_sp']:>10,.2f} {v['d_n']:>2} {v['d_p']:>7,}  O {v.get('o_sp',0):>10,.2f} {v.get('o_n',0):>2} {v.get('o_p',0):>7,}  ДРР {sp/pv*100 if pv else 0:6.2f}%")
tot_sp = sum(v["d_sp"] + v.get("o_sp", 0) for v in allch.values()); tot_p = sum(v["d_p"] + v.get("o_p", 0) for v in allch.values())
print(f"   ИТОГО расход {tot_sp:,.2f} доход {tot_p:,} ДРР {tot_sp/tot_p*100:.2f}%")
json.dump({"rows": res, "ozon": {k: v for k, v in oz.items()}, "all_channels": allch}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "alloc.json"), "w"), ensure_ascii=False, indent=1)
