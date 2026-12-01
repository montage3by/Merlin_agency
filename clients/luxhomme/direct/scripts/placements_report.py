"""Отчёт по площадкам Директа (Reports API, CUSTOM_REPORT): показы, клики, расход, заказы по цели 570909880.
usage: python3 -I placements_report.py DATE_FROM DATE_TO out.tsv [CAMPAIGN_ID ...]
Токен Директа подставляет прокси окружения, в скрипте его нет."""
import json, sys, time, urllib.request, urllib.error

d1, d2, out = sys.argv[1:4]
camps = [int(x) for x in sys.argv[4:]]
body = {"params": {
    "SelectionCriteria": {"DateFrom": d1, "DateTo": d2,
                          **({"Filter": [{"Field": "CampaignId", "Operator": "IN", "Values": [str(c) for c in camps]}]} if camps else {})},
    "Goals": ["570909880"], "AttributionModels": ["AUTO"],
    "FieldNames": ["Date", "CampaignId", "AdGroupName", "AdNetworkType", "Placement", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"],
    "ReportName": f"placements {d1} {d2} {','.join(map(str, camps))} {time.time():.0f}",
    "ReportType": "CUSTOM_REPORT", "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": "YES", "IncludeDiscount": "NO"}}
hdr = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
for i in range(40):
    req = urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=hdr)
    try:
        r = urllib.request.urlopen(req, timeout=180)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{e.code}: {e.read().decode()[:500]}")
    if r.status == 200:
        open(out, "w", encoding="utf-8").write(r.read().decode("utf-8"))
        print("ok", out)
        break
    time.sleep(int(r.headers.get("retryIn", 5)))
else:
    raise SystemExit("отчёт не готов")
