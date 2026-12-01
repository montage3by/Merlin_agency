"""Сводка Директа за ноябрь 2026 из выгрузок collect.py. Вторичные метрики по формулам metrics.md.
usage: python3 -I summary.py > summary.txt"""
import csv, json, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))
num = lambda x: float(x) if x not in ("--", "") else 0.0
G = ("570909880", "577003156", "577003030", "579826240")
rows = list(csv.DictReader(open(os.path.join(HERE, "direct_campaign_day.tsv"), encoding="utf-8"), delimiter="\t"))
dev = list(csv.DictReader(open(os.path.join(HERE, "direct_campaign_device.tsv"), encoding="utf-8"), delimiter="\t"))
utm = json.load(open(os.path.join(HERE, "metrika_utm.json")))
site = json.load(open(os.path.join(HERE, "metrika_site_total.json")))
mdays = json.load(open(os.path.join(HERE, "metrika_days.json")))

SITE = {"716382798": "lux_brand_bf_black20_716382798", "716479084": "lux_product_bf_black20_716479084",
        "716703308": "lux_brand_716703308", "716703431": "lux_feed_bf_716703431", "716705252": "lux_retarget_bf_716705252"}
NAMES = {"716382798": "ЕПК БРЕНД - Черная пятница [BLACK20]", "716479084": "Товарка (фид) - Черная пятница, оплата за клики (удалена)",
         "716703308": "ЕПК | Сайт | Бренд широкие | Luxhommè", "716703431": "ЕПК | Сайт | Товарная фид | ЧП BLACK20",
         "716705252": "ЕПК | Сайт | Ретаргетинг РСЯ | ЧП BLACK20", "716479163": "РСЯ - Черная пятница", "716501638": "Тест MAX - Черная пятница"}
pct = lambda a, b: f"{a / b * 100:.1f}%" if b else "нет"
rub = lambda x: f"{x:,.2f}".replace(",", " ").replace(".", ",")
rub0 = lambda x: f"{x:,.0f}".replace(",", " ")
div = lambda a, b: a / b if b else 0

# Директ по кампаниям
c = collections.defaultdict(collections.Counter)
days = collections.defaultdict(set)
for r in rows:
    k = r["CampaignId"]
    c[k]["show"] += int(r["Impressions"]); c[k]["click"] += int(r["Clicks"]); c[k]["cost"] += num(r["Cost"])
    for g in G:
        c[k]["c" + g] += num(r[f"Conversions_{g}_AUTO"]); c[k]["r" + g] += num(r[f"Revenue_{g}_AUTO"])
    days[k].add(r["Date"])
    if r["CampaignName"] and k not in NAMES:
        NAMES[k] = r["CampaignName"].strip()
# Метрика по utm_campaign
mu = {d["dimensions"][2]["name"]: d["metrics"] for d in utm["data"]}  # visits, orders, revenue, cart, paid
per = lambda k: f"{min(days[k])[8:10]}.{min(days[k])[5:7]}–{max(days[k])[8:10]}.{max(days[k])[5:7]}"

print("## Кампании на сайт (Метрика: последний значимый переход по UTM)")
print("| Кампания | Период | Показы | Клики | CTR | Расход, ₽ | CPC, ₽ | Визиты (Метрика) | Корзины | Заказы | Выручка, ₽ | ДРР | CPO, ₽ | Средний чек, ₽ |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
T = collections.Counter()
order = ["716703308", "716703431", "716705252", "716382798", "716479084"]
for k in order:
    v = c[k]; m = mu.get(SITE[k], [0, 0, 0, 0, 0])
    T.update({"show": v["show"], "click": v["click"], "cost": v["cost"], "vis": m[0], "ord": m[1], "rev": m[2], "cart": m[3], "paid": m[4]})
    print(f"| {NAMES[k]} ({k}) | {per(k)} | {v['show']:,} | {v['click']:,} | {pct(v['click'], v['show'])} | {rub(v['cost'])} | {rub(div(v['cost'], v['click']))} | "
          f"{m[0]:.0f} | {m[3]:.0f} | {m[1]:.0f} | {rub0(m[2])} | {pct(v['cost'], m[2])} | {rub0(div(v['cost'], m[1])) if m[1] else 'нет'} | {rub0(div(m[2], m[1])) if m[1] else 'нет'} |".replace(",", " ", 2))
print(f"| **Итого сайт** | 17–30.11 | {T['show']:,} | {T['click']:,} | {pct(T['click'], T['show'])} | **{rub(T['cost'])}** | {rub(div(T['cost'], T['click']))} | {T['vis']:.0f} | {T['cart']:.0f} | **{T['ord']:.0f}** | **{rub0(T['rev'])}** | **{pct(T['cost'], T['rev'])}** | {rub0(div(T['cost'], T['ord']))} | {rub0(div(T['rev'], T['ord']))} |".replace(",", " ", 2))
print("Оплачено картой (цель 577003030, Метрика):", T["paid"])

print("\n## Конверсии по атрибуции Директа (автоматическая)")
for k in order:
    v = c[k]
    print(NAMES[k], k, "| заказы 570909880:", v["c570909880"], "доход", rub0(v["r570909880"]), "ДРР", pct(v["cost"], v["r570909880"]), "| корзины", v["c577003156"], "| оплачено", v["c577003030"])

# Ozon и прочие
print("\n## Кампании на Ozon и прочие")
oz = collections.Counter()
for k, v in sorted(c.items(), key=lambda x: -x[1]["cost"]):
    if k in SITE: continue
    oz.update({"show": v["show"], "click": v["click"], "cost": v["cost"]})
    print(f"| {NAMES[k]} ({k}) | {per(k)} | {v['show']} | {v['click']} | {rub(v['cost'])} |")
print("Итого не сайт:", oz)
allc = sum(v["cost"] for v in c.values())
print("Расход всего кабинета за ноябрь:", rub(allc), "| сайт", rub(T["cost"]), "| Ozon и прочие", rub(oz["cost"]))

# две схемы
print("\n## Две схемы")
for name, ks in [("17–24.11", ["716382798", "716479084"]), ("25–30.11", ["716703308", "716703431", "716705252"])]:
    cost = sum(c[k]["cost"] for k in ks); cl = sum(c[k]["click"] for k in ks)
    o = sum(mu.get(SITE[k], [0, 0, 0])[1] for k in ks); rv = sum(mu.get(SITE[k], [0, 0, 0])[2] for k in ks)
    print(f"| {name} | {rub(cost)} | {cl} | {o:.0f} | {rub0(rv)} | {pct(cost, rv)} | {rub0(div(cost, o))} |")

# по дням
print("\n## По дням (сайт)")
cd = collections.defaultdict(collections.Counter)
for r in rows:
    if r["CampaignId"] in SITE:
        cd[r["Date"]]["cost"] += num(r["Cost"]); cd[r["Date"]]["click"] += int(r["Clicks"]); cd[r["Date"]]["show"] += int(r["Impressions"])
md = collections.defaultdict(lambda: [0, 0, 0])
for d in mdays["direct"]["data"]:
    if d["dimensions"][1]["name"] in SITE.values():
        x = md[d["dimensions"][0]["name"]]; x[0] += d["metrics"][1]; x[1] += d["metrics"][2]; x[2] += d["metrics"][0]
sd = {d["dimensions"][0]["name"]: d["metrics"] for d in mdays["site"]["data"]}
S = collections.Counter()
for d in sorted(set(cd) | set(md)):
    o, rv, _ = md[d]; so, srv = sd.get(d, [0, 0, 0])[1], sd.get(d, [0, 0, 0])[2]
    S.update({"cost": cd[d]["cost"], "o": o, "rv": rv, "so": so, "srv": srv})
    print(f"| {d[8:10]}.{d[5:7]} | {cd[d]['show']} | {cd[d]['click']} | {rub(cd[d]['cost'])} | {o:.0f} | {rub0(rv)} | {pct(cd[d]['cost'], rv)} | {so:.0f} | {rub0(srv)} |")
print("итого 17–30.11:", {k: round(v, 2) for k, v in S.items()}, "доля заказов", pct(S["o"], S["so"]), "доля выручки", pct(S["rv"], S["srv"]))

# сайт за ноябрь
t = site["total"]["totals"]
print("\n## Сайт за ноябрь (Метрика, все источники): визиты", t[0], "заказы", t[1], "выручка", t[2], "корзины", t[3], "оплачено", t[4])
for d in site["by_source"]["data"]:
    print("  ", d["dimensions"][0]["name"], d["metrics"])
print("Доля Директа в заказах сайта за ноябрь:", pct(T["ord"], t[1]), "в выручке:", pct(T["rev"], t[2]))

# устройства
print("\n## Устройства (сайт)")
dv = collections.defaultdict(collections.Counter)
for r in dev:
    if r["CampaignId"] in SITE:
        x = dv[r["Device"]]; x["show"] += int(r["Impressions"]); x["click"] += int(r["Clicks"]); x["cost"] += num(r["Cost"]); x["o"] += num(r["Conversions_570909880_AUTO"]); x["r"] += num(r["Revenue_570909880_AUTO"])
for k, x in dv.items():
    print(f"| {k} | {x['show']} | {x['click']} | {rub(x['cost'])} | {pct(x['cost'], T['cost'])} | {x['o']:.0f} |")
