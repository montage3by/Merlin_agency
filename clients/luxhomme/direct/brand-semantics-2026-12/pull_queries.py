"""Поисковые запросы Директа помесячно (Reports API, лимит 1 млн строк на отчёт). Оставляем только брендовые и все запросы брендовых кампаний.
usage: python3 -I pull_queries.py"""
import csv, io, json, re, time, urllib.request, urllib.error
HDR = {"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json", "processingMode": "auto",
       "returnMoneyInMicros": "false", "skipReportHeader": "true", "skipReportSummary": "true"}
BR = re.compile(r"(?<![а-яa-z])(lux\s?e?\s?hom+e?|luxhom\w*|luxehom\w*|люкс\s?х[оа]у?м\w*|люксхом\w*|лухом\w*|люхом\w*|лакс\s?хом\w*|air\s?chef|aerlyn|cleneo|aqvion|eco\s?steam|air\s?stea?m|caffio|crema\s?x|u\s?fit|u\s?clean|sc[\s-]?100|steamly)(?![а-яa-z])", re.I)
MONTHS = [("2026-08-01", "2026-08-31"), ("2026-09-01", "2026-09-30"), ("2026-10-01", "2026-10-31"), ("2026-11-01", "2026-11-30"), ("2026-12-01", "2026-12-02")]
out = open("direct_brand_queries.tsv", "w", encoding="utf-8", newline="")
w = csv.writer(out, delimiter="\t"); w.writerow(["Month", "CampaignId", "CampaignName", "Query", "Impressions", "Clicks", "Cost", "Conversions"])
for d1, d2 in MONTHS:
    body = {"params": {"SelectionCriteria": {"DateFrom": d1, "DateTo": d2}, "Goals": ["570909880"], "AttributionModels": ["AUTO"],
                       "FieldNames": ["CampaignId", "CampaignName", "Query", "Impressions", "Clicks", "Cost", "Conversions"],
                       "ReportName": f"bq {d1} {time.time():.0f}", "ReportType": "SEARCH_QUERY_PERFORMANCE_REPORT", "DateRangeType": "CUSTOM_DATE",
                       "Format": "TSV", "IncludeVAT": "YES", "IncludeDiscount": "NO"}}
    for _ in range(200):
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports", data=json.dumps(body).encode(), headers=HDR), timeout=300)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{d1} {e.code} {e.read().decode()[:300]}")
        if r.status == 200:
            break
        time.sleep(int(r.headers.get("retryIn", 10)))
    rows = list(csv.DictReader(io.StringIO(r.read().decode("utf-8")), delimiter="\t"))
    kept = 0
    for x in rows:
        if BR.search(x["Query"]) or "бренд" in x["CampaignName"].lower() or "brand" in x["CampaignName"].lower():
            w.writerow([d1[:7], x["CampaignId"], x["CampaignName"], x["Query"], x["Impressions"], x["Clicks"], x["Cost"], x["Conversions_570909880_AUTO"]]); kept += 1
    print(d1[:7], "строк", len(rows), "оставлено", kept, "ЛИМИТ!" if len(rows) >= 1000000 else "", flush=True)
out.close()
