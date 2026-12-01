"""Сбор статистики Директа за ноябрь 2026 (только чтение): Reports API Директа и API Метрики.
Токены подставляет прокси окружения. usage: python3 -I collect.py
Выход: direct_campaign_day.tsv (кампания × день × тип площадки), direct_campaign_device.tsv,
metrika_utm.json (визиты, заказы и выручка по utm_campaign, последний значимый переход), metrika_site_total.json."""
import json, os, time, urllib.parse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
D1, D2 = "2026-11-01", "2026-11-30"
GOALS = ["570909880", "577003156", "577003030", "579826240"]
COUNTER = 103914820


def report(fields, name, out):
    body = {"params": {"SelectionCriteria": {"DateFrom": D1, "DateTo": D2}, "Goals": GOALS, "AttributionModels": ["AUTO"],
                       "FieldNames": fields, "ReportName": f"{name} {time.time():.0f}", "ReportType": "CUSTOM_REPORT",
                       "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": "YES", "IncludeDiscount": "NO"}}
    hdr = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
           "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
    for _ in range(60):
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=hdr), timeout=180)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{name} {e.code}: {e.read().decode()[:400]}")
        if r.status == 200:
            open(os.path.join(HERE, out), "w", encoding="utf-8").write(r.read().decode("utf-8"))
            print("ok", out)
            return
        time.sleep(int(r.headers.get("retryIn", 5)))
    raise SystemExit(f"{name}: не готов")


def metrika(params):
    q = urllib.parse.urlencode({"ids": COUNTER, "date1": D1, "date2": D2, "accuracy": "full", "limit": 1000, **params})
    r = urllib.request.urlopen(urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + q, headers={"Authorization": "OAuth x"}), timeout=120)
    return json.load(r)


report(["Date", "CampaignId", "CampaignName", "AdNetworkType", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "lux nov day", "direct_campaign_day.tsv")
report(["CampaignId", "CampaignName", "Device", "Impressions", "Clicks", "Cost", "Conversions", "Revenue"], "lux nov device", "direct_campaign_device.tsv")

m = "ym:s:visits,ym:s:goal570909880reaches,ym:s:goal570909880revenue,ym:s:goal577003156reaches,ym:s:goal577003030reaches"
utm = metrika({"dimensions": "ym:s:lastsignUTMSource,ym:s:lastsignUTMMedium,ym:s:lastsignUTMCampaign", "metrics": m,
               "filters": "ym:s:lastsignUTMSource=='yandex'"})
json.dump(utm, open(os.path.join(HERE, "metrika_utm.json"), "w"), ensure_ascii=False, indent=1)
site = metrika({"metrics": m})
src = metrika({"dimensions": "ym:s:lastsignTrafficSource", "metrics": m})
json.dump({"total": site, "by_source": src}, open(os.path.join(HERE, "metrika_site_total.json"), "w"), ensure_ascii=False, indent=1)
print("metrika ok: строк UTM", len(utm["data"]), "| итог сайта", site["totals"])

# по дням: Директ по utm_campaign и весь сайт
days = metrika({"dimensions": "ym:s:date,ym:s:lastsignUTMCampaign", "metrics": m, "filters": "ym:s:lastsignUTMSource=='yandex'", "sort": "ym:s:date"})
site_days = metrika({"dimensions": "ym:s:date", "metrics": m, "sort": "ym:s:date"})
json.dump({"direct": days, "site": site_days}, open(os.path.join(HERE, "metrika_days.json"), "w"), ensure_ascii=False, indent=1)
print("metrika по дням ok")
