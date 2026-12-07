"""Визиты 17–29.11 с UTM последнего значимого перехода и целями (Logs API Метрики), для сверки с заказами WooCommerce. Только чтение. usage: python3 -I logs_visits_nov.py"""
import json, time, urllib.parse, urllib.request, urllib.error
C = "https://api-metrika.yandex.net/management/v1/counter/103914820"
H = {"Authorization": "OAuth x"}
F = "ym:s:visitID,ym:s:date,ym:s:lastsignUTMSource,ym:s:lastsignUTMCampaign,ym:s:goalsID,ym:s:goalsPrice,ym:s:goalsDateTime"


def req(url, method="GET"):
    return urllib.request.urlopen(urllib.request.Request(url, method=method, headers=H), timeout=180)


q = urllib.parse.urlencode({"date1": "2026-11-17", "date2": "2026-11-29", "fields": F, "source": "visits"})
try:
    r = json.load(req(f"{C}/logrequests?{q}", "POST"))
except urllib.error.HTTPError as e:
    raise SystemExit(e.read().decode()[:500])
rid = r["log_request"]["request_id"]; print("request", rid)
for _ in range(120):
    s = json.load(req(f"{C}/logrequest/{rid}"))["log_request"]
    if s["status"] == "processed": break
    time.sleep(5)
rows = []
for p in s["parts"]:
    rows += req(f"{C}/logrequest/{rid}/part/{p['part_number']}/download").read().decode().splitlines()
open("logs_visits.tsv", "w", encoding="utf-8").write("\n".join(rows)); print("rows", len(rows) - 1)
req(f"{C}/logrequest/{rid}/clean", "POST")
