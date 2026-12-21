"""ДРР по артикулам, неделя 14–20.12.2026 (метод как 07–13.12, ../drr-by-sku-2026-12-07_13/alloc.py).
Расход с НДС: CUSTOM_REPORT по группам и объявлениям 14–20.12 (21.12).
- бренд 716703308: по группам; группа «Бренд» (каталог) общая; Aerlyn 0 ₽;
- ручная 717226651: группы Caffio, CremaX, Dual Pro (заказов с меткой нет, на сайт целиком идет по артикулам);
- товарная 716703431: 0 ₽ (оплата за «Заказ оплачен», Директ не списал);
- ретаргетинг 716705252: 2 списания по 2 135 ₽, объявления на Dual Pro и на категорию кофемашин.
Заказы: orders_2026-12-14_2026-12-20.json (orders.py). Медийки Ozon за неделю нет (выгрузки не присланы)."""
import json, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
O = json.load(open(os.path.join(HERE, "orders_2026-12-14_2026-12-20.json")))
CAT = {"coffee": {"COFMASHCAP4V1", "COFMASHROZH", "COFMASHPOMOL"}, "aero": {"AEROGRIL55L2", "AEROGRIL2CHASHI"},
       "wash": {"VACCLWASH", "VACCLCOMPACT"}, "aerlyn": {"VACCLDRY"}, "mops": {"SHVPAREKCHB2", "SHVPAR7V1CH", "SHVPAR3D"},
       "vibro": {"VIPLATB"}, "robot": {"ROBOTOKONKVADR"}}
BRAND = [("gen", 5666.46 + 4830.07), ("mops", 355.08), ("wash", 2800.61), ("aerlyn", 0.0), ("coffee", 1291.29), ("aero", 546.06), ("vibro", 84.92), ("robot", 16.20)]
MANUAL = [("p:COFMASHROZH", 1420.78), ("p:COFMASHPOMOL", 513.51), ("p:AEROGRIL2CHASHI", 959.23)]
FEED = [("p:AEROGRIL2CHASHI", 0.0)]
RET = [("p:AEROGRIL2CHASHI", 2135.00), ("coffee", 2135.00)]
SPEND = {"Бренд ЕПК": BRAND, "Бренд: Caffio и CremaX": MANUAL, "Товарная (AirChef Dual Pro)": FEED, "Ретаргетинг": RET}
assert abs(sum(v for _, v in BRAND) - 15590.69) < 0.01 and abs(sum(v for _, v in MANUAL) - 2893.52) < 0.01 and abs(sum(v for _, v in RET) - 4270) < 0.01

def alloc(items, rows):
    out, lost = defaultdict(float), 0.0
    for k, v in items:
        tgt = rows if k == "gen" else [r for r in rows if (r[0] == k[2:] if k.startswith("p:") else r[0] in CAT[k])]
        rev = sum(r[2] for r in tgt)
        if not tgt or not rev: lost += v; continue
        for r in tgt: out[r[0]] += v * r[2] / rev
    return out, lost

res = {"blocks": {}, "site": {}}
for camp, items in SPEND.items():
    rows = [(k, n, p) for k, (n, p) in O["by_campaign"].get(camp, {}).items()]
    out, lost = alloc(items, rows)
    res["blocks"][camp] = {"spend": round(sum(v for _, v in items), 2), "lost": round(lost, 2), "rows": [(k, round(out.get(k, 0), 2), n, p) for k, n, p in rows]}
    print(f"== {camp}: расход {sum(v for _, v in items):,.2f}, на товары без заказов {lost:,.2f}")
    for k, sp, n, p in res["blocks"][camp]["rows"]: print(f"   {k:16s} заказов {n:>2} выручка {p:>8,} расход {sp:>9,.2f} ДРР {sp/p*100:6.2f}%")
SKUS = [k for k in O["site"] if k.isupper() or k.startswith(("COF", "VAC", "AER", "SHV", "VIP", "ROB"))]
SKUS = [k for k in SKUS if not k.startswith("gift")]
rows = [(k, O["site"][k][0], O["site"][k][1]) for k in SKUS]
allitems = BRAND + MANUAL + FEED + RET
out, lost = alloc(allitems, rows)
res["site"] = {"spend": round(sum(v for _, v in allitems), 2), "lost": round(lost, 2), "orders": O["site_orders"], "rows": [(k, round(out.get(k, 0), 2), n, p) for k, n, p in rows],
               "other": {k: v for k, v in O["site"].items() if k not in SKUS}}
print(f"== Сайт целиком: расход {res['site']['spend']:,.2f}, не распределено {lost:,.2f}, заказов {O['site_orders']}")
for k, sp, n, p in res["site"]["rows"]: print(f"   {k:16s} {n:>2} {p:>8,} {sp:>9,.2f} ДРР {sp/p*100:6.2f}%")
print("   вне строк:", res["site"]["other"])
json.dump(res, open(os.path.join(HERE, "alloc.json"), "w"), ensure_ascii=False, indent=1)
