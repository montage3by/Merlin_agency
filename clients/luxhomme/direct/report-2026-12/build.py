"""Декабрьский блок «Общей статистики» (01–27.12) по артикулам. Метод как conv.py 23.12:
бренд и ручная — по группам объявлений, ретаргетинг — по объявлениям (ссылка объявления), товарная — по страницам входа Метрики (utm lux_feed).
Внутри категории: расход делится по выручке заказов строки, клики и корзины по числу заказов; группа/объявление без заказов в категории — в «Без заказов».
Заказ относится к артикулу с наибольшей суммой строки, выручка = сумма заказа. Расход без НДС, корзина = цель 703386190 (LSC), заказы и выручка — оплаченные заказы WooCommerce по метке."""
import json, collections
d = json.load(open("data.json"))
NAMES = {"VACCLDRY": "Aerlyn", "ROBOTOKONKVADR": "uClean Max", "VIPLATB": "виброплатформа", "COFMASHPOMOL": "CremaX", "COFMASHROZH": "Caffio",
         "AEROGRIL2CHASHI": "AirChef Dual Pro", "VACCLCOMPACT": "Cleneo Pro", "SHVPAR7V1CH": "SC-100 Max", "SHVPAREKCHB2": "EcoSteam Pro"}
CAT = {"gen": None, "Бренд": None, "Паровые швабры": {"SHVPAR7V1CH", "SHVPAREKCHB2", "SHVPAR3D"}, "Моющие пылесосы": {"VACCLCOMPACT", "VACCLWASH"},
       "Aerlyn": {"VACCLDRY"}, "Кофемашины": {"COFMASHROZH", "COFMASHPOMOL", "COFMASHCAP4V1"}, "Аэрогрили": {"AEROGRIL2CHASHI", "AEROGRIL55L2"},
       "Виброплатформы": {"VIPLATB"}, "Робот-мойщик окон": {"ROBOTOKONKVADR"}, "Caffio Professional (COFMASHROZH)": {"COFMASHROZH"},
       "CremaX (COFMASHPOMOL)": {"COFMASHPOMOL"}, "AirChef Dual Pro (AEROGRIL2CHASHI)": {"AEROGRIL2CHASHI"}}
NONE_NAME = {"Aerlyn": "Aerlyn", "Робот-мойщик окон": "uClean Max", "Виброплатформы": "виброплатформы", "Моющие пылесосы": "моющие пылесосы",
             "CremaX (COFMASHPOMOL)": "CremaX", "AirChef Dual Pro (AEROGRIL2CHASHI)": "AirChef Dual Pro", "Caffio Professional (COFMASHROZH)": "Caffio"}
num = lambda v: float(v) if v not in ("--", "", None) else 0.0
ords = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
for o in d["orders"]:
    s = max(o["items"], key=lambda x: x[1])[0]; ords[o["camp"]][s][0] += 1; ords[o["camp"]][s][1] += o["total"]
def alloc(camp, units):  # units: (cat_key, cost, clicks, carts, none_label)
    rows = collections.defaultdict(lambda: [0.0, 0.0, 0.0]); none, nonelab = [0.0, 0.0, 0.0], []
    od = ords[camp]
    for key, cost, cl, ca, lab in units:
        tg = [s for s in od if CAT[key] is None or s in CAT[key]]
        if not tg:
            none[0] += cost; none[1] += cl; none[2] += ca
            if lab and lab not in nonelab and (cost or cl): nonelab.append(lab)
            continue
        rv, n = sum(od[s][1] for s in tg), sum(od[s][0] for s in tg)
        for s in tg:
            rows[s][0] += cost * od[s][1] / rv; rows[s][1] += cl * od[s][0] / n; rows[s][2] += ca * od[s][0] / n
    return rows, none, nonelab
G = {g["AdGroupName"]: g for g in d["grp"]}
camp = {c["CampaignId"]: c for c in d["camp"]}
U = {}
U["716703308"] = [(n, num(g["Cost"]), num(g["Clicks"]), num(g["Conversions_703386190_LSCCD"]), NONE_NAME.get(n)) for n, g in G.items() if g["CampaignId"] == "716703308"]
U["717226651"] = [(n, num(g["Cost"]), num(g["Clicks"]), num(g["Conversions_703386190_LSCCD"]), NONE_NAME.get(n)) for n, g in G.items() if g["CampaignId"] == "717226651"]
AD = {"1928018705810119467": "gen", "1928018745539221672": "gen", "1928018754128355801": "gen", "1928556229557611990": "gen",
      "1928018705810119468": "AirChef Dual Pro (AEROGRIL2CHASHI)", "1928018745539221674": "AirChef Dual Pro (AEROGRIL2CHASHI)", "1928556229557611991": "AirChef Dual Pro (AEROGRIL2CHASHI)",
      "1928018705810119469": "Кофемашины", "1928018754128355802": "Кофемашины", "1928556229557611992": "Кофемашины",
      "1928018745539221673": "Aerlyn", "1928018754128355803": "Паровые швабры"}
U["716705252"] = [(AD[a["AdId"]], num(a["Cost"]), num(a["Clicks"]), num(a["Conversions_703386190_LSCCD"]), NONE_NAME.get(AD[a["AdId"]])) for a in d["ads"]]
SLUG = {"/products/airgrill-dual-pro": ("AirChef Dual Pro (AEROGRIL2CHASHI)", None), "/products/caffio-professional": ("Caffio Professional (COFMASHROZH)", None),
        "/products/cremax": ("CremaX (COFMASHPOMOL)", None), "/products/coffee": ("x:COFMASHCAP4V1", None),
        "/products/kompaktnyj-moyushhij-pylesos-cleneo-pro": ("x:VACCLCOMPACT", "Cleneo Pro"), "/products/vertikalnyj-suhoj-pylesos-aerlyn": ("Aerlyn", None),
        "/products/ufit-2d": ("Виброплатформы", None), "/catalog": ("gen", None)}
CAT["x:COFMASHCAP4V1"] = {"COFMASHCAP4V1"}; CAT["x:VACCLCOMPACT"] = {"VACCLCOMPACT"}
fc = camp["716703431"]; vs = sum(v for _, v, _ in d["feed"]); cs = sum(c for _, _, c in d["feed"])
U["716703431"] = [(SLUG[p][0], num(fc["Cost"]) * v / vs, num(fc["Clicks"]) * v / vs, num(fc["Conversions_703386190_LSCCD"]) * c / cs, SLUG[p][1] or NONE_NAME.get(SLUG[p][0]))
                  for p, v, c in d["feed"]]
def ints(vals, total):  # округление с сохранением суммы
    fl = [int(v) for v in vals]; rest = round(total) - sum(fl)
    for i in sorted(range(len(vals)), key=lambda i: -(vals[i] - fl[i]))[:max(rest, 0)]: fl[i] += 1
    return fl
OUT = {}
for cid in ("716703308", "716703431", "716705252", "717226651"):
    rows, none, nl = alloc(cid, U[cid]); od = ords[cid]
    sk = sorted(rows, key=lambda s: (-od[s][1]))
    keys = sk + (["NONE"] if any(none) else [])
    vals = [rows[s] for s in sk] + ([none] if any(none) else [])
    c = camp[cid]; tot = (num(c["Cost"]), num(c["Clicks"]), num(c["Conversions_703386190_LSCCD"]))
    cl = ints([v[1] for v in vals], tot[1]); ca = ints([v[2] for v in vals], tot[2])
    cost = [round(v[0], 2) for v in vals]; cost[0] = round(cost[0] + tot[0] - sum(cost), 2)
    OUT[cid] = {"imp": int(num(c["Impressions"])), "rows": [{"sku": k, "cost": cost[i], "clicks": cl[i], "carts": ca[i],
                "orders": od[k][0] if k != "NONE" else 0, "rev": od[k][1] if k != "NONE" else 0,
                "label": ("Без заказов: " + ", ".join(nl)) if k == "NONE" else k} for i, k in enumerate(keys)]}
    print(cid, tot, round(sum(cost), 2), sum(cl), sum(ca), sum(od[k][0] for k in sk), sum(od[k][1] for k in sk))
    for r in OUT[cid]["rows"]: print("  ", r)
OUT["716887296"] = {"cost": num(camp["716887296"]["Cost"]), "imp": int(num(camp["716887296"]["Impressions"])), "clicks": int(num(camp["716887296"]["Clicks"]))}
json.dump(OUT, open("block.json", "w"), ensure_ascii=False, indent=1)
