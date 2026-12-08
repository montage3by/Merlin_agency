"""Заказы «Оформить через Яндекс» (YCP) против Метрики и Директа. Только чтение, без персональных данных.

usage: python3 -I check_ycp.py 2026-12-01 2026-12-07 [workdir]

1. WooCommerce: заказы с оплатой yastore_ycp (номер сайта, номер YCP, время, сумма, статус, артикул, промокод, UTM).
2. Метрика 103914820 (Logs API): автоцель 570909880 с той же суммой за 45 минут до заказа и 10 после,
   и был ли у этого посетителя клик из Директа до события.
3. Директ: по дням расход и конверсии кампаний с оплатой за конверсии (без НДС, атрибуция AUTO).
Ключи подставляет прокси среды, в коде заглушки.
"""
import collections, csv, datetime as dt, io, json, re, sys, time, urllib.error, urllib.parse, urllib.request

D1, D2 = sys.argv[1], sys.argv[2]
WD = sys.argv[3] if len(sys.argv) > 3 else "."
COUNTER = "103914820"
CAMP = {"716703308": "бренд", "716703431": "товарная", "716705252": "ретаргетинг", "716887296": "РСЯ НГ"}
GOALS = {"570909880": "автоцель", "703386212": "заказ создан", "703386237": "заказ оплачен"}


def wc_orders():
    res, page = [], 1
    while True:
        q = urllib.parse.urlencode({"after": D1 + "T00:00:00", "before": D2 + "T23:59:59", "status": "any", "per_page": 100, "page": page})
        r = urllib.request.urlopen(f"https://luxhomme.store/wp-json/wc/v3/orders?{q}", timeout=120)
        res += json.load(r)
        if page >= int(r.headers.get("X-WP-TotalPages", 1)):
            return res
        page += 1


def metrika_logs():
    base = f"https://api-metrika.yandex.net/management/v1/counter/{COUNTER}"
    h = {"Authorization": "OAuth x"}
    call = lambda url, m="GET": urllib.request.urlopen(urllib.request.Request(url, method=m, headers=h), timeout=180)
    f = "ym:s:clientID,ym:s:dateTime,ym:s:lastsignTrafficSource,ym:s:lastDirectClickOrder,ym:s:goalsID,ym:s:goalsPrice,ym:s:goalsDateTime"
    d0 = (dt.date.fromisoformat(D1) - dt.timedelta(days=14)).isoformat()  # клики Директа за 2 недели до периода
    q = urllib.parse.urlencode({"date1": d0, "date2": D2, "fields": f, "source": "visits"})
    rid = json.load(call(f"{base}/logrequests?{q}", "POST"))["log_request"]["request_id"]
    for _ in range(180):
        s = json.load(call(f"{base}/logrequest/{rid}"))["log_request"]
        if s["status"] == "processed":
            break
        time.sleep(5)
    text = ""
    for p in s["parts"]:
        part = call(f"{base}/logrequest/{rid}/part/{p['part_number']}/download").read().decode()
        text += part if not text else part.split("\n", 1)[1]
    call(f"{base}/logrequest/{rid}/clean", "POST")
    return list(csv.DictReader(io.StringIO(text), delimiter="\t"))


def direct_report():
    body = {"params": {"SelectionCriteria": {"DateFrom": D1, "DateTo": D2, "Filter": [
        {"Field": "CampaignId", "Operator": "IN", "Values": ["716703431", "716705252"]}]},
        "Goals": list(GOALS), "AttributionModels": ["AUTO"],
        "FieldNames": ["Date", "CampaignId", "Cost", "Conversions", "Revenue"],
        "ReportName": "ycp_%d" % time.time(), "ReportType": "CUSTOM_REPORT", "DateRangeType": "CUSTOM_DATE",
        "Format": "TSV", "IncludeVAT": "NO", "IncludeDiscount": "NO"}}
    hdr = {"Authorization": "Bearer x", "Accept-Language": "ru", "processingMode": "auto",
           "skipReportHeader": "true", "skipReportSummary": "true", "returnMoneyInMicros": "false"}
    for _ in range(40):
        r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports",
                                                          data=json.dumps(body).encode(), headers=hdr))
        if r.status == 200:
            return list(csv.DictReader(io.StringIO(r.read().decode()), delimiter="\t"))
        time.sleep(int(r.headers.get("retryIn", "5")))
    raise SystemExit("отчет Директа не готов")


orders = [o for o in wc_orders() if o["payment_method"] == "yastore_ycp"]
logs = metrika_logs()
rep = direct_report()

clicks, events = collections.defaultdict(list), []
for r in logs:
    c = r["ym:s:clientID"]
    if r["ym:s:lastDirectClickOrder"]:
        clicks[c].append((dt.datetime.fromisoformat(r["ym:s:dateTime"]), CAMP.get(r["ym:s:lastDirectClickOrder"], r["ym:s:lastDirectClickOrder"])))
    ids = re.findall(r"\d+", r["ym:s:goalsID"])
    pr = re.findall(r"[\d.]+", r["ym:s:goalsPrice"])
    ts = re.findall(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", r["ym:s:goalsDateTime"])
    for g, p, t in zip(ids, pr, ts):
        if g in GOALS:
            events.append((dt.datetime.fromisoformat(t), g, round(float(p) / 1000), r["ym:s:lastsignTrafficSource"], c))


events.sort()


def last_click(c, t):
    h = sorted(x for x in clicks[c] if x[0] <= t)
    return f"{h[-1][1]} {h[-1][0]:%d.%m %H:%M}" if h else "нет"


print(f"## Заказы YCP {D1} – {D2}\n")
print("| Заказ сайта | YCP | Создан (МСК) | Сумма, ₽ | Статус | Артикул | Промокод | UTM | Автоцель с той же суммой: время, источник, клик Директа |")
print("|---|---|---|---|---|---|---|---|---|")
for o in sorted(orders, key=lambda x: x["date_created"]):
    m = {d["key"]: d["value"] for d in o["meta_data"]}
    t = dt.datetime.fromisoformat(o["date_created"])
    amt = round(float(o["total"]))
    near = [e for e in events if e[1] == "570909880" and e[2] == amt and -2700 <= (e[0] - t).total_seconds() <= 600]
    cand = "; ".join(f"{e[0]:%H:%M} {e[3]}, {last_click(e[4], e[0])}" for e in near) or "нет событий"
    utm = m.get("_lh_order_utm")
    utm = utm.get("utm_campaign", "") if isinstance(utm, dict) else (utm or "")
    print(f"| {o['id']} | {m.get('_yastore_order_number', '')} | {t:%d.%m %H:%M} | {amt} | {o['status']} | "
          f"{','.join(i.get('sku') or '?' for i in o['line_items'])} | {','.join(c['code'] for c in o['coupon_lines'])} | {utm} | {cand} |")

print("\n## Директ: кампании с оплатой за конверсии, без НДС, атрибуция AUTO\n")
print("| Дата | Кампания | Расход, ₽ | Автоцель: конв. / «доход», ₽ | Заказ создан | Заказ оплачен |")
print("|---|---|---|---|---|---|")
v = lambda r, k: r.get(k, "--").replace("--", "0")
for r in sorted(rep, key=lambda r: (r["CampaignId"], r["Date"])):
    print(f"| {r['Date']} | {CAMP[r['CampaignId']]} | {r['Cost']} | {v(r, 'Conversions_570909880_AUTO')} / {v(r, 'Revenue_570909880_AUTO')} | "
          f"{v(r, 'Conversions_703386212_AUTO')} | {v(r, 'Conversions_703386237_AUTO')} |")

print("\n## Автоцель в визитах из ретаргетинга и товарной (за это кампании платили до 07.12)\n")
for e in events:
    if e[1] == "570909880" and e[0].date() >= dt.date.fromisoformat(D1):
        lc = [x for x in clicks[e[4]] if x[0] <= e[0]]
        if lc and sorted(lc)[-1][1] in ("товарная", "ретаргетинг"):
            done = [x for x in events if x[4] == e[4] and x[1] == "703386212" and 0 <= (x[0] - e[0]).total_seconds() <= 600]
            print(f"- {e[0]:%d.%m %H:%M:%S} {e[2]} ₽, {last_click(e[4], e[0])}, {'заказ создан на сайте' if done else 'заказа на сайте нет'}")
