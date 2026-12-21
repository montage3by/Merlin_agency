"""Оплаченные заказы WooCommerce 14–20.12 по артикулам: по кампаниям Директа (метка в заказе) и сайт целиком.
Выручка заказа делится по строкам пропорционально сумме строк, чтобы сумма по артикулам равнялась выручке заказов.
Персональные данные не сохраняются. usage: python3 -I orders.py 2026-12-14 2026-12-20"""
import json, os, sys, urllib.parse, urllib.request
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "daily-check"))
D1, D2 = sys.argv[1], sys.argv[2]
src = open(os.path.join(HERE, "..", "daily-check", "daily_check.py"), encoding="utf-8").read()
ns = {"sys": sys}; sys.argv = ["x", D1]; exec(src.split("def direct(")[0], ns)
label, PAID, CAMPS = ns["label"], ns["PAID"], ns["CAMPS"]
def utm(o):
    for m in o.get("meta_data", []):
        if m["key"] == "_lh_order_utm":
            v = m["value"]; return json.loads(v) if isinstance(v, str) else v
    return {}
by = defaultdict(lambda: defaultdict(lambda: [0, 0.0])); site = defaultdict(lambda: [0, 0.0]); n_site = 0; rev_site = 0.0; small = 0
for page in range(1, 20):
    q = urllib.parse.urlencode({"after": D1 + "T00:00:00", "before": D2 + "T23:59:59", "status": "any", "per_page": 100, "page": page})
    r = json.load(urllib.request.urlopen(f"https://luxhomme.store/wp-json/wc/v3/orders?{q}", timeout=200))
    if not r: break
    for o in r:
        if o["status"] not in PAID: continue
        tot = float(o["total"])
        if tot < 100: small += 1; continue  # подарочные сертификаты по 1 ₽ и разовые коды
        lines = [(i.get("sku") or i["name"], i["quantity"], float(i["total"])) for i in o["line_items"]]
        s = sum(x[2] for x in lines) or 1
        n_site += 1; rev_site += tot
        l = label(utm(o)); c = CAMPS.get(l)
        for sku, q_, lt in lines:
            share = tot * lt / s
            site[sku][0] += 1; site[sku][1] += share
            if c: by[c][sku][0] += 1; by[c][sku][1] += share
out = {"period": [D1, D2], "site_orders": n_site, "site_rev": round(rev_site), "small_skipped": small,
       "site": {k: [v[0], round(v[1])] for k, v in sorted(site.items(), key=lambda t: -t[1][1])},
       "by_campaign": {c: {k: [v[0], round(v[1])] for k, v in sorted(d.items(), key=lambda t: -t[1][1])} for c, d in by.items()}}
json.dump(out, open(os.path.join(HERE, f"orders_{D1}_{D2}.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
