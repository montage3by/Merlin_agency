"""Сворачивает выгрузку geo_report.py до субъектов РФ (справочник GeoRegions Директа), только кампании на сайт (без OZON).
usage: python3 -I aggregate.py geo_raw.tsv out.csv"""
import csv, sys
from collections import defaultdict
sys.path.insert(0, "../ny20-rebuild-2026-12")
from dapi import call

src, out = sys.argv[1:3]
geo = {x["GeoRegionId"]: x for x in call("dictionaries", "get", {"DictionaryNames": ["GeoRegions"]}, v="v5")["GeoRegions"]}


def subject(i):
    i = int(i)
    for _ in range(20):
        x = geo.get(i)
        if not x:
            return "Не определено"
        if x["GeoRegionType"] in ("Federation subject", "Country", "Federal district", "World"):
            return x["GeoRegionName"]
        i = x["ParentId"]
    return "Не определено"


num = lambda v: float(v) if v not in ("--", "") else 0.0
agg = defaultdict(lambda: [0.0] * 5)
for r in csv.DictReader(open(src, encoding="utf-8"), delimiter="\t"):
    if "OZON" in r["CampaignName"].upper():
        continue
    a = agg[(subject(r["LocationOfPresenceId"]), r["CampaignName"])]
    for k, f in enumerate(["Impressions", "Clicks", "Cost", "Conversions_570909880_AUTO", "Revenue_570909880_AUTO"]):
        a[k] += num(r[f])
with open(out, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Субъект", "Кампания", "Показы", "Клики", "Расход с НДС", "Заказы 570909880", "Доход 570909880"])
    for (s, c), a in sorted(agg.items(), key=lambda x: (-x[1][2], x[0])):
        if a[0] or a[2]:
            w.writerow([s, c, int(a[0]), int(a[1]), round(a[2], 2), round(a[3], 2), round(a[4], 2)])
print("ok", out, len(agg))
