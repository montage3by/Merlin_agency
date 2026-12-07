"""Расход Директа за ноябрь с НДС по кампаниям (только чтение). usage: python3 -I spend_nov.py"""
import json, time, urllib.request, urllib.error
HDR = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
body = {"params": {"SelectionCriteria": {"DateFrom": "2026-11-01", "DateTo": "2026-11-30"},
                   "FieldNames": ["CampaignId", "CampaignName", "Impressions", "Clicks", "Cost"],
                   "ReportName": f"nov spend vat {time.time():.0f}", "ReportType": "CAMPAIGN_PERFORMANCE_REPORT",
                   "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": "YES", "IncludeDiscount": "NO"}}
for _ in range(90):
    try:
        r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=HDR), timeout=180)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{e.code}: {e.read().decode()[:400]}")
    if r.status == 200:
        open("spend_nov_vat.tsv", "w", encoding="utf-8").write(r.read().decode()); break
    time.sleep(int(r.headers.get("retryIn", 5)))
print(open("spend_nov_vat.tsv", encoding="utf-8").read())
