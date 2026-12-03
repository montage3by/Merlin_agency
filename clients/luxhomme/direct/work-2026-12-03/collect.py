"""Проверка 4 кампаний NEWYEAR20 за 01.12–02.12 (только чтение). usage: python3 -I collect.py"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
D1, D2 = "2026-12-01", "2026-12-03"
C = ["716703308", "716703431", "716705252", "716887296"]
HDR = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}


def report(rtype, fields, out, extra=None):
    sel = {"DateFrom": D1, "DateTo": D2, "Filter": [{"Field": "CampaignId", "Operator": "IN", "Values": C}]}
    body = {"params": {"SelectionCriteria": sel, "Goals": ["570909880", "577003156"], "AttributionModels": ["AUTO"], "FieldNames": fields,
                       "ReportName": f"{out} {time.time():.0f}", "ReportType": rtype, "DateRangeType": "CUSTOM_DATE", "Format": "TSV",
                       "IncludeVAT": "YES", "IncludeDiscount": "NO", **(extra or {})}}
    for _ in range(60):
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=HDR), timeout=180)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{out} {e.code}: {e.read().decode()[:400]}")
        if r.status == 200:
            open(out, "w", encoding="utf-8").write(r.read().decode()); print("ok", out); return
        time.sleep(int(r.headers.get("retryIn", 5)))


report("CUSTOM_REPORT", ["Date", "CampaignId", "AdGroupName", "AdNetworkType", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "direct_day_group.tsv")
report("CUSTOM_REPORT", ["CampaignId", "AdNetworkType", "Placement", "Impressions", "Clicks", "Cost", "Conversions"], "placements.tsv")
report("SEARCH_QUERY_PERFORMANCE_REPORT", ["CampaignId", "Query", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "queries.tsv")
q = urllib.parse.urlencode({"ids": 103914820, "date1": D1, "date2": D2, "accuracy": "full", "limit": 1000,
                            "dimensions": "ym:s:date,ym:s:lastsignUTMSource,ym:s:lastsignUTMCampaign",
                            "metrics": "ym:s:visits,ym:s:goal570909880reaches,ym:s:goal570909880revenue,ym:s:goal577003156reaches"})
m = json.load(urllib.request.urlopen(urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + q, headers={"Authorization": "OAuth x"}), timeout=120))
json.dump(m, open("metrika.json", "w"), ensure_ascii=False, indent=1); print("ok metrika", len(m["data"]))
