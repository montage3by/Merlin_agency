"""Декабрь 01–27.12: данные для блока «Общей статистики» по артикулам. Только чтение. Пишет data.json."""
import csv, io, json, time, urllib.parse, urllib.request, collections
D, D2 = "2026-12-01", "2026-12-27"
PAID = {"processing", "paid", "preparing", "collected", "delivery", "waiting", "ozon-pvz", "completed"}
H = {"Authorization": "Bearer x", "Accept-Language": "ru", "processingMode": "auto", "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
def rep(rtype, fields, cids, name):
    body = {"params": {"SelectionCriteria": {"DateFrom": D, "DateTo": D2, "Filter": [{"Field": "CampaignId", "Operator": "IN", "Values": [str(c) for c in cids]}]},
            "Goals": ["703386190", "703386237"], "AttributionModels": ["LSC"], "FieldNames": fields, "ReportName": f"{name} {time.time():.0f}",
            "ReportType": rtype, "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": "NO", "IncludeDiscount": "NO"}}
    for _ in range(80):
        r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=H), timeout=300)
        if r.status == 200: return list(csv.DictReader(io.StringIO(r.read().decode()), delimiter="\t"))
        time.sleep(int(r.headers.get("retryIn", 5)))
    raise SystemExit("нет отчета")
camp = rep("CAMPAIGN_PERFORMANCE_REPORT", ["CampaignId", "Impressions", "Clicks", "Cost", "Conversions"], [716703308, 716703431, 716705252, 717226651, 716887296, 717323071], "c")
grp = rep("ADGROUP_PERFORMANCE_REPORT", ["CampaignId", "AdGroupId", "AdGroupName", "Impressions", "Clicks", "Cost", "Conversions"], [716703308, 717226651], "g")
ads = rep("AD_PERFORMANCE_REPORT", ["CampaignId", "AdId", "Impressions", "Clicks", "Cost", "Conversions"], [716705252], "a")
# Метрика: входы с меткой фида
q = urllib.parse.urlencode({"ids": 103914820, "date1": D, "date2": D2, "metrics": "ym:s:visits,ym:s:goal703386190reaches", "dimensions": "ym:s:startURLPath",
                            "filters": "ym:s:UTMCampaign=~'^lux_feed'", "limit": 200, "accuracy": "full"})
met = json.load(urllib.request.urlopen(urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + q, headers={"Authorization": "OAuth x"}), timeout=120))
feed = [(d["dimensions"][0]["name"], d["metrics"][0], d["metrics"][1]) for d in met["data"]]
# заказы
def label(u):
    c = (u or {}).get("utm_campaign", "") or ""
    if (u or {}).get("utm_source") not in ("yandex", "ya"): return "other"
    for k, cid in (("lux_brand_coffee", "717226651"), ("lux_brand_airsteam", "717323071"), ("lux_brand", "716703308"), ("lux_feed", "716703431"), ("lux_retarget", "716705252"), ("lux_rsya", "716887296"), ("lux_ny", "716887296")):
        if c.startswith(k): return cid
    return "other"
res, page = [], 1
while True:
    qq = urllib.parse.urlencode({"after": D + "T00:00:00", "before": D2 + "T23:59:59", "status": "any", "per_page": 100, "page": page})
    r = urllib.request.urlopen(f"https://luxhomme.store/wp-json/wc/v3/orders?{qq}", timeout=120); res += json.load(r)
    if page >= int(r.headers.get("X-WP-TotalPages", 1)): break
    page += 1
orders = []
for o in res:
    if o["status"] not in PAID: continue
    u = None
    for m in o.get("meta_data", []):
        if m["key"] == "_lh_order_utm": u = m["value"] if isinstance(m["value"], dict) else (json.loads(m["value"]) if m["value"] else None)
    lab = label(u)
    if lab == "other": continue
    items = [(l.get("sku") or "", float(l["total"])) for l in o["line_items"]]
    orders.append({"camp": lab, "total": float(o["total"]), "items": items})
json.dump({"camp": camp, "grp": grp, "ads": ads, "feed": feed, "orders": orders}, open("data.json", "w"), ensure_ascii=False, indent=1)
print(len(camp), len(grp), len(ads), len(feed), len(orders))
