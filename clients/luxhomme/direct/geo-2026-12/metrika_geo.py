"""Метрика по регионам: визиты, заказы (570909880 «Автосбор: заказ оформлен», 579826240 «Покупка» по URL) и доход, все источники и только реклама.
usage: python3 -I metrika_geo.py DATE1 DATE2 out.json. Токен подставляет прокси окружения."""
import json, sys, urllib.parse, urllib.request
d1, d2, out = sys.argv[1:4]
res = {}
for name, flt in [("all", None), ("ad", "ym:s:lastsignTrafficSource=='ad'")]:
    p = {"ids": 103914820, "date1": d1, "date2": d2, "accuracy": "full", "limit": 1000,
         "dimensions": "ym:s:regionArea,ym:s:regionCity",
         "metrics": "ym:s:visits,ym:s:goal570909880reaches,ym:s:goal570909880revenue,ym:s:goal579826240reaches"}
    if flt: p["filters"] = flt
    m = json.load(urllib.request.urlopen(urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + urllib.parse.urlencode(p), headers={"Authorization": "OAuth x"}), timeout=120))
    res[name] = [{"area": r["dimensions"][0]["name"], "city": r["dimensions"][1]["name"], "m": r["metrics"]} for r in m["data"]]
    print(name, len(res[name]), m["totals"])
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
