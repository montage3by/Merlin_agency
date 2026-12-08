"""Поисковые запросы товарных (фид) кампаний и Ozon-кампании AirChef Dual Pro из Reports API.
usage: python3 -I pull_queries.py  -> queries_raw.tsv (деньги без НДС)"""
import csv, io, json, time, urllib.request, urllib.error
HDR = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
CAMPS = [716703431, 716479084, 712758276]
GOALS = ["703386212", "703386237", "570909880"]
body = {"params": {"SelectionCriteria": {"DateFrom": "2026-11-01", "DateTo": "2026-12-08",
                                         "Filter": [{"Field": "CampaignId", "Operator": "IN", "Values": [str(c) for c in CAMPS]}]},
                   "Goals": GOALS, "AttributionModels": ["AUTO"],
                   "FieldNames": ["CampaignId", "CampaignName", "Query", "TargetingCategory", "Impressions", "Clicks", "Cost", "Conversions"],
                   "ReportName": f"feedsem {time.time():.0f}", "ReportType": "SEARCH_QUERY_PERFORMANCE_REPORT",
                   "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": "NO", "IncludeDiscount": "NO"}}
for _ in range(200):
    try:
        r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=HDR), timeout=300)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{e.code} {e.read().decode()[:500]}")
    if r.status == 200:
        break
    time.sleep(int(r.headers.get("retryIn", 10)))
txt = r.read().decode("utf-8")
open("queries_raw.tsv", "w", encoding="utf-8").write(txt)
rows = list(csv.DictReader(io.StringIO(txt), delimiter="\t"))
print("строк", len(rows), "колонки", list(rows[0].keys()) if rows else None)
from collections import Counter
c = Counter(x["CampaignId"] for x in rows); print(c)
