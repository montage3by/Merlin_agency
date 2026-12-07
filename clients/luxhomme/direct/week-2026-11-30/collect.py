"""Неделя 30.11-06.12.2026: выгрузка Директа и Метрики (только чтение). usage: python3 -I collect.py"""
import json, time, urllib.parse, urllib.request, urllib.error
D1, D2 = "2026-11-30", "2026-12-06"
HDR = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
GOALS = ["570909880", "577003156", "577003030"]


def report(rtype, fields, out, d1=D1, d2=D2, flt=None):
    sel = {"DateFrom": d1, "DateTo": d2}
    if flt: sel["Filter"] = flt
    body = {"params": {"SelectionCriteria": sel, "Goals": GOALS, "AttributionModels": ["AUTO"], "FieldNames": fields,
                       "ReportName": f"{out} {time.time():.0f}", "ReportType": rtype, "DateRangeType": "CUSTOM_DATE", "Format": "TSV",
                       "IncludeVAT": "YES", "IncludeDiscount": "NO"}}
    for _ in range(90):
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=HDR), timeout=180)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{out} {e.code}: {e.read().decode()[:400]}")
        if r.status == 200:
            open(out, "w", encoding="utf-8").write(r.read().decode()); print("ok", out); return
        time.sleep(int(r.headers.get("retryIn", 5)))


def metrika(dims, metrics, out, d1=D1, d2=D2, filters=None):
    p = {"ids": 103914820, "date1": d1, "date2": d2, "accuracy": "full", "limit": 2000, "dimensions": dims, "metrics": metrics}
    if filters: p["filters"] = filters
    m = json.load(urllib.request.urlopen(urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + urllib.parse.urlencode(p),
                                                                headers={"Authorization": "OAuth x"}), timeout=120))
    json.dump(m, open(out, "w"), ensure_ascii=False, indent=1); print("ok", out, len(m["data"]))


report("CUSTOM_REPORT", ["Date", "CampaignId", "CampaignName", "AdGroupName", "AdNetworkType", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "direct_day_group.tsv")
report("CUSTOM_REPORT", ["CampaignId", "CampaignName", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "direct_prev_week.tsv", "2026-11-23", "2026-11-29")
report("CUSTOM_REPORT", ["CampaignId", "AdId", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "ads.tsv")
report("CUSTOM_REPORT", ["CampaignId", "AdNetworkType", "Placement", "Impressions", "Clicks", "Cost", "Conversions"], "placements.tsv")
report("SEARCH_QUERY_PERFORMANCE_REPORT", ["CampaignId", "Query", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "queries.tsv")
report("CUSTOM_REPORT", ["CampaignId", "Device", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "devices.tsv")
G = "ym:s:visits,ym:s:goal570909880reaches,ym:s:goal570909880revenue,ym:s:goal577003030reaches,ym:s:goal577003156reaches,ym:s:goal703386212reaches,ym:s:bounceRate"
metrika("ym:s:lastsignUTMSource,ym:s:lastsignUTMCampaign", G, "metrika_utm.json")
metrika("ym:s:date,ym:s:lastsignTrafficSource", G, "metrika_sources_day.json")
metrika("ym:s:lastsignUTMSource,ym:s:lastsignUTMCampaign", G, "metrika_utm_prev.json", "2026-11-23", "2026-11-29")
metrika("ym:s:lastsignTrafficSource", G, "metrika_sources_prev.json", "2026-11-23", "2026-11-29")
