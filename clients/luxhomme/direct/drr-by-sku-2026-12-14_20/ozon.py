"""Медийка Ozon 14–20.12, 2 кабинета (выгрузки «Статистика по кампаниям» от Ираклия 21.12): итог и по артикулу из названия кампании.
Заказы = «Продано товаров» + «после просмотра», продажи = «Продажи» + «после просмотра»."""
import json, os, openpyxl
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "..", "ozon-media", "stat-2026-12-14", "raw")
oz = defaultdict(lambda: [0, 0, 0.0, 0, 0.0, 0]); cab = {}
for f in sorted(os.listdir(RAW)):
    t = [0, 0, 0.0, 0, 0.0, 0]
    for r in list(openpyxl.load_workbook(os.path.join(RAW, f), data_only=True).active.iter_rows(values_only=True))[1:]:
        if not r or not r[0]: continue
        vals = (r[7], r[8], float(r[12]), r[13] + r[14], float(r[15]) + float(r[16]), 1)
        a = oz[r[1].split()[0]]
        for i, v in enumerate(vals): a[i] += v; t[i] += v
    cab[f] = t
tot = [sum(c[i] for c in cab.values()) for i in range(6)]
for f, t in cab.items(): print(f, "показы", t[0], "клики", t[1], f"расход {t[2]:,.2f}", "заказы", t[3], f"продажи {t[4]:,.0f}", "кампаний", t[5])
print("ИТОГО", tot[0], tot[1], f"{tot[2]:,.2f}", tot[3], f"{tot[4]:,.0f}", f"ДРР {tot[2]/tot[4]*100:.2f}%")
for k, a in sorted(oz.items(), key=lambda t: -t[1][2]):
    print(f"   {k:16s} {a[0]:>7} {a[1]:>5} {a[2]:>10,.2f} {a[3]:>3} {a[4]:>9,.0f} {a[5]:>2}  " + (f"ДРР {a[2]/a[4]*100:.2f}%" if a[4] else "нет продаж"))
json.dump({"cabinets": cab, "total": tot, "by_sku": oz}, open(os.path.join(HERE, "ozon.json"), "w"), ensure_ascii=False, indent=1)
