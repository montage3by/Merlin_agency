"""Сводка по кампаниям сайта: Директ (direct_day_group.tsv) + Метрика по визитам (logs_visits.tsv).
Заказы = «main: Заказ создан» 703386212; доход заказа = цена цели 570909880 в том же визите (суммы в целях main сайт не передает).
usage: python3 -I summary.py 2026-11-30 2026-12-06"""
import csv, collections, json, sys
D1, D2 = sys.argv[1], sys.argv[2]
CAMP = {"716703308": "Брендовая", "716703431": "Товарная (фид)", "716705252": "Ретаргетинг", "716887296": "РСЯ Новый год"}


def num(x):
    try: return float(x)
    except ValueError: return 0.0


S = {k: collections.Counter() for k in CAMP}
for r in csv.DictReader(open("direct_day_group.tsv", encoding="utf-8"), delimiter="\t"):
    if D1 <= r["Date"] <= D2 and r["CampaignId"] in S:
        s = S[r["CampaignId"]]
        s["cost"] += num(r["Cost"]); s["impr"] += num(r["Impressions"]); s["clicks"] += num(r["Clicks"])
        s["d_conv"] += num(r["Conversions_570909880_AUTO"]); s["d_rev"] += num(r["Revenue_570909880_AUTO"])
for r in csv.DictReader(open("logs_visits.tsv", encoding="utf-8"), delimiter="\t"):
    if not (D1 <= r["ym:s:date"] <= D2) or r["ym:s:lastsignUTMSource"] not in ("yandex", "ya"): continue
    k = next((c for c in CAMP if c in r["ym:s:lastsignUTMCampaign"]), None)
    if not k: continue
    ids = json.loads(r["ym:s:goalsID"] or "[]"); pr = json.loads(r["ym:s:goalsPrice"] or "[]")
    s = S[k]; s["visits"] += 1
    s["carts"] += ids.count(577003156); s["carts_visits"] += 577003156 in ids
    auto = [p / 1000 for g, p in zip(ids, pr) if g == 570909880]
    s["auto_n"] += len(auto); s["auto_rev"] += sum(auto)
    n = ids.count(703386212)
    if n:
        s["orders"] += n; s["rev"] += sum(sorted(set(auto), reverse=True)[:n]); s["orders_no_price"] += max(0, n - len(set(auto)))
T = collections.Counter()
for k, s in S.items():
    T.update(s)
for k, s in list(S.items()) + [("ИТОГО", T)]:
    name = CAMP.get(k, k)
    print(f"{name:16} cost {s['cost']:9.2f} impr {s['impr']:6.0f} clicks {s['clicks']:5.0f} CTR {100*s['clicks']/max(s['impr'],1):5.2f}% "
          f"carts {s['carts']:3.0f} (visits {s['carts_visits']:3.0f}) orders {s['orders']:2.0f} rev {s['rev']:9.0f} "
          f"DRR {100*s['cost']/s['rev'] if s['rev'] else 0:5.1f}% | no_price {s['orders_no_price']:.0f} | autosbor {s['auto_n']:.0f} {s['auto_rev']:.0f} | direct_goal {s['d_conv']:.0f} {s['d_rev']:.0f}")
