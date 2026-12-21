"""ДРР по артикулам 01–20.12: Директ (строки артикулов декабрьского блока «Общей статистики» после дополнения до 01–20.12, без НДС)
+ медийка Ozon по артикулу из названия кампании (07–13.12 и 14–20.12; 01–06.12 без разбивки, выгрузки по кампаниям не сохранены)."""
import json, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
D = {  # артикул: (расход без НДС, заказы, доход) по строкам кампаний после дополнения
 "COFMASHROZH": [(4833.68,7,101627),(13726.55,2,29488),(18633.77,1,13433),(464.34,1,14877)],
 "COFMASHPOMOL": [(5996.56,6,139202),(1750.00,3,70075)],
 "AEROGRIL2CHASHI": [(2612.42,3,34587),(6454.66,4,53165)],
 "COFMASHCAP4V1": [(2865.37,9,67428),(4369.82,1,7233)],
 "VACCLCOMPACT": [(4367.30,3,42220)],
 "SHVPAR7V1CH": [(1707.21,5,36898),(7383.20,2,11992)],
 "SHVPAREKCHB2": [(310.38,1,4712),(5.80,1,3832)],
 "AEROGRIL55L2": [(893.29,2,8374),(5.92,1,3910)],
 "SHVPAR3D": [(885.56,3,23877)], "ROBOTOKONKVADR": [(259.02,1,7889)], "VIPLATB": [(190.16,1,3870)]}
D_NOORD = 1511.96 + 10337.25 + 4625.52 + 1570.74 + 2371.74  # строки «Без заказов» и РСЯ
d = {k: [round(sum(x[0] for x in v), 2), sum(x[1] for x in v), sum(x[2] for x in v)] for k, v in D.items()}
dtot = round(sum(v[0] for v in d.values()) + D_NOORD, 2)
assert abs(dtot - (79481.23 + 18650.99)) < 0.05, dtot
MAP = {"AEROGRIL55L": "AEROGRIL55L2", "SHVPAREKCHB": "SHVPAREKCHB2", "VIPLATB2": "VIPLATB"}
o = defaultdict(lambda: [0.0, 0, 0, 0, 0])  # расход, заказы, продажи, показы, клики
w1 = json.load(open(os.path.join(HERE, "..", "drr-by-sku-2026-12-07_13", "alloc.json")))["ozon"]
w2 = json.load(open(os.path.join(HERE, "ozon.json")))["by_sku"]
for src in (w1, w2):
    for k, a in src.items():
        t = o[MAP.get(k, k)]; t[0] += a[2]; t[1] += a[3]; t[2] += a[4]; t[3] += a[0]; t[4] += a[1]
o = {k: [round(v[0], 2), v[1], round(v[2]), v[3], v[4]] for k, v in o.items()}
O_0106 = [68793.93, 40, 538042, 312689, 1562]
otot = round(sum(v[0] for v in o.values()) + O_0106[0], 2)
assert abs(otot - 157764.71) < 0.05, otot
keys = sorted(set(d) | set(o), key=lambda k: -((d.get(k, [0])[0]) + (o.get(k, [0])[0])))
print("Директ 01–20 без НДС:", dtot, "из них без заказов/РСЯ:", round(D_NOORD, 2)); print("Ozon 01–20:", otot)
for k in keys:
    a = d.get(k, [0, 0, 0]); b = o.get(k, [0, 0, 0, 0, 0]); sp = a[0] + b[0]; p = a[2] + b[2]
    print(f"{k:16s} Д {a[0]:>9,.2f} {a[1]:>2} {a[2]:>7,} | O {b[0]:>9,.2f} {b[1]:>2} {b[2]:>7,} | всего {sp:>10,.2f} {a[1]+b[1]:>3} {p:>8,} ДРР {sp/p*100 if p else 0:.2f}%")
json.dump({"direct": d, "direct_noorders": round(D_NOORD, 2), "ozon": o, "ozon_0106": O_0106, "keys": keys}, open(os.path.join(HERE, "sku_01_20.json"), "w"), ensure_ascii=False, indent=1)
