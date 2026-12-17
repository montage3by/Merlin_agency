"""Ежедневный отчет по Директу на сайт за день: Директ (расход с НДС и без, показы, клики, конверсии Метрики)
и заказы WooCommerce по меткам кампаний. Только чтение, персональные данные не выводятся.

usage: python3 -I daily_check.py 2026-12-08 [2026-12-14]
Ключи подставляет прокси среды, в коде заглушки.
"""
import collections, csv, io, json, sys, time, urllib.parse, urllib.request

D = sys.argv[1]
D2 = sys.argv[2] if len(sys.argv) > 2 else D  # 17.12: период, второй аргумент — дата конца
GOALS = {"703386190": "Корзины", "703386212": "Заказ создан", "703386237": "Заказ оплачен"}
PAID = {"processing", "paid", "preparing", "collected", "delivery", "waiting", "ozon-pvz", "completed"}  # 11.12: добавлены «Оплачен», «Ожидает получения», «Ожидает в ПВЗ»
CAMPS = collections.OrderedDict([("716703308", "Бренд ЕПК"), ("717226651", "Бренд: Caffio и CremaX"),
                                 ("716703431", "Товарная (AirChef Dual Pro)"), ("716705252", "Ретаргетинг"),
                                 ("716887296", "РСЯ Новый год"), ("717323071", "Бренд: AirSteam Pro"), ("716382798", "Бренд ЧП (ноябрь)"), ("716479084", "Товарная за клики (ноябрь)")])


def label(utm):
    c = (utm or {}).get("utm_campaign", "") or ""
    if (utm or {}).get("utm_source") not in ("yandex", "ya"):  # 16.12: встречается utm_source=ya
        return "без UTM" if not c else c
    for key, cid in (("lux_brand_coffee", "717226651"), ("lux_brand_airsteam", "717323071"), ("lux_brand", "716703308"), ("lux_feed", "716703431"),
                     ("lux_retarget", "716705252"), ("lux_rsya", "716887296"), ("lux_ny", "716887296")):
        if c.startswith(key):
            return cid
    return c


def direct(vat):
    body = {"params": {"SelectionCriteria": {"DateFrom": D, "DateTo": D2},
                       "Goals": list(GOALS), "AttributionModels": ["LSC"],
                       "FieldNames": ["CampaignId", "Impressions", "Clicks", "Cost", "Conversions"],
                       "ReportName": f"daily {D} {vat} {time.time():.0f}", "ReportType": "CUSTOM_REPORT",
                       "DateRangeType": "CUSTOM_DATE", "Format": "TSV", "IncludeVAT": vat, "IncludeDiscount": "NO"}}
    hdr = {"Authorization": "Bearer x", "Accept-Language": "ru", "processingMode": "auto", "returnMoneyInMicros": "false",
           "skipReportHeader": "true", "skipReportSummary": "true"}
    for _ in range(60):
        r = urllib.request.urlopen(urllib.request.Request("https://api.direct.yandex.com/json/v5/reports",
                                                          data=json.dumps(body).encode(), headers=hdr), timeout=300)
        if r.status == 200:
            return {x["CampaignId"]: x for x in csv.DictReader(io.StringIO(r.read().decode()), delimiter="\t")}
        time.sleep(int(r.headers.get("retryIn", 5)))
    raise SystemExit("отчет Директа не готов")


def orders():
    res, page = [], 1
    while True:
        q = urllib.parse.urlencode({"after": D + "T00:00:00", "before": D2 + "T23:59:59", "status": "any", "per_page": 100, "page": page})
        r = urllib.request.urlopen(f"https://luxhomme.store/wp-json/wc/v3/orders?{q}", timeout=120)
        res += json.load(r)
        if page >= int(r.headers.get("X-WP-TotalPages", 1)):
            break
        page += 1
    out = []
    for o in res:
        utm = None
        for m in o.get("meta_data", []):
            if m["key"] == "_lh_order_utm":
                utm = m["value"] if isinstance(m["value"], dict) else (json.loads(m["value"]) if m["value"] else None)
        out.append({"id": o["id"], "status": o["status"], "total": float(o["total"]), "pay": o.get("payment_method_title") or o.get("payment_method") or "",
                    "pm": o.get("payment_method", ""), "coupons": [c["code"].lower() for c in o.get("coupon_lines", [])],
                    "items": [(l.get("sku") or "", l["quantity"], float(l["total"])) for l in o.get("line_items", [])],
                    "lab": label(utm)})
    return out


def n(v):
    return int(v) if str(v).isdigit() else 0


def rub(v):
    return f"{v:,.2f}".replace(",", " ").replace(".", ",")


def pct(a, b):
    return f"{a / b * 100:.1f}%".replace(".", ",") if b else ""


nv, wv, ords = direct("NO"), direct("YES"), orders()
paid = [o for o in ords if o["status"] in PAID]
by = collections.defaultdict(lambda: [0, 0.0])
for o in paid:
    by[o["lab"]][0] += 1; by[o["lab"]][1] += o["total"]

print(f"## Директ на сайт, {D}" + (f" – {D2}" if D2 != D else "") + "\n")
print("| Кампания | Расход с НДС, ₽ | Расход без НДС, ₽ | Показы | Клики | CTR | Корзины | Заказ создан | Заказ оплачен (Метрика) | Оплачено по метке заказа | Выручка оплаченных, ₽ | ДРР с НДС |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
T = [0.0, 0.0, 0, 0, 0, 0, 0, 0, 0.0]
for cid, name in CAMPS.items():
    a, b = nv.get(cid), wv.get(cid)
    if not a and not by.get(cid):
        continue
    a = a or {}; b = b or {}
    cw, cn = float(b.get("Cost", 0) or 0), float(a.get("Cost", 0) or 0)
    im, cl = n(a.get("Impressions", 0)), n(a.get("Clicks", 0))
    g = [sum(n(v) for kk, v in a.items() if kk.startswith(f"Conversions_{k}_")) for k in GOALS]  # Директ отдает LSC как LSCCD
    po, pr = by.get(cid, [0, 0.0])
    for i, v in enumerate([cw, cn, im, cl, *g, po]):
        T[i] += v
    T[8] += pr
    print(f"| {name} | {rub(cw)} | {rub(cn)} | {im} | {cl} | {pct(cl, im)} | {g[0]} | {g[1]} | {g[2]} | {po} | {rub(pr)} | {pct(cw, pr)} |")
print(f"| Итого | {rub(T[0])} | {rub(T[1])} | {T[2]} | {T[3]} | {pct(T[3], T[2])} | {T[4]} | {T[5]} | {T[6]} | {T[7]} | {rub(T[8])} | {pct(T[0], T[8])} |")
other = [c for c in set(nv) | set(wv) if c not in CAMPS]
if other:
    print("\nДругие кампании с расходом:", ", ".join(f"{c}: {rub(float(wv.get(c, {}).get('Cost', 0) or 0))} с НДС" for c in other))

print(f"\n## Заказы WooCommerce, {D}" + (f" – {D2}" if D2 != D else "") + "\n")
st = collections.Counter(o["status"] for o in ords)
print(f"- Создано: {len(ords)} на {rub(sum(o['total'] for o in ords))} ₽; оплачено: {len(paid)} на {rub(sum(o['total'] for o in paid))} ₽"
      f"; ошибка оплаты: {st.get('failed', 0)}; отменено: {st.get('cancelled', 0)}; ждут оплаты: {st.get('pending', 0) + st.get('on-hold', 0)}.")
print("- Оплаченные по метке: " + "; ".join(f"{CAMPS.get(k, k)} {v[0]} на {rub(v[1])} ₽" for k, v in sorted(by.items(), key=lambda t: -t[1][1])))
print("- Оплата: " + ", ".join(f"{k or 'не указано'} {v}" for k, v in collections.Counter(o["pay"] for o in paid).most_common()))
print("- Промокоды в оплаченных: " + ", ".join(f"{k} {v}" for k, v in collections.Counter((o["coupons"] or ["без промокода"])[0] for o in paid).most_common()))
sku = collections.defaultdict(lambda: [0, 0.0])
for o in paid:
    for s, q, t in o["items"]:
        sku[s][0] += q; sku[s][1] += t
print("- Артикулы оплаченных (шт. / ₽ по строкам): " + ", ".join(f"{k} {v[0]} / {rub(v[1])}" for k, v in sorted(sku.items(), key=lambda t: -t[1][1])))
dsku = collections.defaultdict(list)
for o in paid:
    if o["lab"] in CAMPS:
        dsku[CAMPS[o["lab"]]] += [s for s, q, t in o["items"]]
if dsku:
    print("- Что купили с меток Директа: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in dsku.items()))
fails = collections.Counter(CAMPS.get(o["lab"], o["lab"]) for o in ords if o["status"] == "failed")
if fails:
    print("- Ошибка оплаты по меткам: " + ", ".join(f"{k} {v}" for k, v in fails.most_common()))
