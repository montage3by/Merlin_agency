"""РСЯ «Новый год NEWYEAR20» (TextCampaign, только сети): 01–31.12.2026, бюджет до 10 000 ₽ в месяц (недельный лимит 2 300 ₽),
оплата за конверсии с ДРР 20% по цели 570909880 «Заказ оформлен». Креативы 16:9 из Luxhomme_NEWYEAR20_Creatives.zip (01_RSYa).
Токен Директа подставляет прокси окружения. usage: python3 -I create_rsya_ny20.py create|moderate"""
import base64, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.direct.yandex.com/json/"
STATE = os.path.join(HERE, "state.json")
SRC = 716705252  # ретаргетинг ЧП: берём исключённые площадки и минус-слова


def call(service, method, params, v="v5"):
    req = urllib.request.Request(API + v + "/" + service, data=json.dumps({"method": method, "params": params}).encode(),
                                 headers={"Authorization": "Bearer x", "Accept-Language": "ru", "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    if "error" in r:
        raise SystemExit(f"{service}.{method}: {r['error']}")
    return r["result"]


def ids(res, key):
    out = []
    for x in res[key]:
        if x.get("Errors"):
            raise SystemExit(f"{key}: {x['Errors']}")
        if x.get("Warnings"):
            print("  warning:", x["Warnings"])
        out.append(x["Id"])
    return out


UTM = "utm_source=yandex&utm_medium=cpc&utm_campaign=lux_rsya_ny20_{campaign_id}&utm_content={ad_id}_{source_type}&utm_term={keyword}"
S = "https://luxhomme.store"
ADS = [  # креатив, заголовок, заголовок 2, текст (интересы), текст (ретаргетинг), ссылка
    ("general", "Новогодние подарки Luxhommè: −20%", "Промокод NEWYEAR20",
     "Аэрогрили, кофемашины, пылесосы и швабры. Скидка 20% на весь заказ до 31.12.",
     "Вы смотрели технику Luxhommè. Промокод NEWYEAR20: −20% на весь заказ до 31.12.", "/catalog"),
    ("airgrill", "Аэрогриль AirChef Dual Pro: −20%", "Промокод NEWYEAR20",
     "Две чаши на 7 и 5 литров, 18 программ. NEWYEAR20: −20% на весь заказ до 31.12.",
     "Вы смотрели AirChef Dual Pro. Промокод NEWYEAR20: −20% на весь заказ до 31.12.", "/products/airgrill-dual-pro"),
    ("coffee", "Кофемашина CremaX: −20%", "Промокод NEWYEAR20",
     "Встроенная кофемолка, два капучинатора. NEWYEAR20: −20% на весь заказ до 31.12.",
     "Кофемашина CremaX с кофемолкой. Промокод NEWYEAR20: −20% на весь заказ до 31.12.", "/products/cremax"),
    ("mop", "Паровая швабра SC-100 Max: −20%", "Промокод NEWYEAR20",
     "Пол, мебель и одежда паром без химии. NEWYEAR20: −20% на весь заказ до 31.12.",
     "Паровая швабра SC-100 Max. Промокод NEWYEAR20: −20% на весь заказ до 31.12.", "/products/sc-100"),
    ("vacuum", "Пылесос Aerlyn: −20%", "Промокод NEWYEAR20",
     "Беспроводной, до 60 минут работы. NEWYEAR20: −20% на весь заказ до 31.12.",
     "Беспроводной пылесос Aerlyn. Промокод NEWYEAR20: −20% на весь заказ до 31.12.", "/products/vertikalnyj-suhoj-pylesos-aerlyn"),
]
KEYWORDS = ["подарок на новый год", "что подарить на новый год", "подарок маме на новый год", "подарок жене на новый год",
            "подарок родителям на новый год", "бытовая техника в подарок", "аэрогриль купить", "аэрогриль с двумя чашами",
            "кофемашина для дома", "кофемашина зерновая купить", "паровая швабра купить", "вертикальный пылесос купить",
            "беспроводной пылесос для дома", "моющий пылесос купить", "виброплатформа купить"]
RETARGET = [42053261, 42323849, 41103866]  # посетили сайт за 540 и 14 дней без покупки; положили в корзину, не оплатили
SITELINKS = [("Весь каталог −20%", "/catalog", "Скидка 20% на весь заказ по промокоду NEWYEAR20 до 31.12."),
             ("Кофемашины", "/catalog/kofemashiny", "Выберите свою модель. NEWYEAR20: −20% на весь заказ."),
             ("Аэрогрили", "/catalog/aerogrili", "AirChef и Dual Pro. NEWYEAR20: −20% на весь заказ."),
             ("Моющие пылесосы", "/catalog/moyushchie-pylesosy", "Для пола и мягкой мебели. −20% с NEWYEAR20."),
             ("Паровые швабры", "/catalog/parovye-shvabry", "Выберите модель. Скидка 20% с NEWYEAR20."),
             ("Доставка", "/delivery", "Посмотрите способы, стоимость и сроки доставки.")]


def create():
    for a in ADS:
        assert len(a[1]) <= 56 and len(a[2]) <= 30 and len(a[3]) <= 81 and len(a[4]) <= 81, (a[0], len(a[1]), len(a[3]), len(a[4]))
    src = call("campaigns", "get", {"SelectionCriteria": {"Ids": [SRC]}, "FieldNames": ["ExcludedSites", "NegativeKeywords"]}, "v501")["Campaigns"][0]
    excluded = src["ExcludedSites"]["Items"]
    neg = sorted(set(src["NegativeKeywords"]["Items"] + ["бесплатно", "своими руками", "скачать"]))
    st = {}
    camp = {"Name": "Сайт | РСЯ | Новый год NEWYEAR20", "StartDate": "2026-12-01", "EndDate": "2026-12-31",
            "NegativeKeywords": {"Items": neg}, "ExcludedSites": {"Items": excluded},
            "TextCampaign": {"BiddingStrategy": {"Search": {"BiddingStrategyType": "SERVING_OFF"},
                                                 "Network": {"BiddingStrategyType": "PAY_FOR_CONVERSION_CRR",
                                                             "PayForConversionCrr": {"Crr": 20, "GoalId": 570909880, "WeeklySpendLimit": 2300 * 10 ** 6}}},
                             "Settings": [{"Option": "ADD_METRICA_TAG", "Value": "YES"}],
                             "CounterIds": {"Items": [103914820]}, "AttributionModel": "AUTO"}}
    st["campaign_id"] = ids(call("campaigns", "add", {"Campaigns": [camp]}, "v501"), "AddResults")[0]
    print("кампания", st["campaign_id"], "исключённых площадок", len(excluded))
    groups = [{"Name": "Ретаргетинг: были на сайте, не купили", "CampaignId": st["campaign_id"], "RegionIds": [225], "TrackingParams": UTM},
              {"Name": "Новогодние подарки: интересы", "CampaignId": st["campaign_id"], "RegionIds": [225], "TrackingParams": UTM}]
    st["group_retarget"], st["group_interest"] = ids(call("adgroups", "add", {"AdGroups": groups}, "v501"), "AddResults")
    print("группы", st["group_retarget"], st["group_interest"])
    st["audience_targets"] = ids(call("audiencetargets", "add", {"AudienceTargets": [{"AdGroupId": st["group_retarget"], "RetargetingListId": r} for r in RETARGET]}), "AddResults")
    st["keywords"] = ids(call("keywords", "add", {"Keywords": [{"AdGroupId": st["group_interest"], "Keyword": k} for k in KEYWORDS]}), "AddResults")
    print("аудитории", len(st["audience_targets"]), "фраз", len(st["keywords"]))
    st["sitelink_set"] = ids(call("sitelinks", "add", {"SitelinksSets": [{"Sitelinks": [{"Title": t, "Href": S + h, "Description": d} for t, h, d in SITELINKS]}]}), "AddResults")[0]
    st["callout_new"] = ids(call("adextensions", "add", {"AdExtensions": [{"Callout": {"CalloutText": "Промокод NEWYEAR20"}}]}), "AddResults")[0]
    callouts = [45316992, 45316999, st["callout_new"]]  # Официальный магазин; Скидка 20% на весь заказ; Промокод NEWYEAR20
    imgs = [{"ImageData": base64.b64encode(open(os.path.join(HERE, "creatives", f"{a[0]}_1600x900.jpg"), "rb").read()).decode(), "Name": f"lux_ny20_{a[0]}_1600x900"} for a in ADS]
    res = call("adimages", "add", {"AdImages": imgs})["AddResults"]
    for x in res:
        if x.get("Errors"):
            raise SystemExit(f"adimages: {x['Errors']}")
    st["images"] = {a[0]: x["AdImageHash"] for a, x in zip(ADS, res)}
    print("картинки", st["images"])
    ads = []
    for g, text_i in ((st["group_retarget"], 4), (st["group_interest"], 3)):
        for a in ADS:
            ads.append({"AdGroupId": g, "TextAd": {"Title": a[1], "Title2": a[2], "Text": a[text_i], "Href": S + a[5], "Mobile": "NO",
                                                   "AdImageHash": st["images"][a[0]], "SitelinkSetId": st["sitelink_set"], "AdExtensionIds": callouts}})
    st["ads"] = [str(i) for i in ids(call("ads", "add", {"Ads": ads}, "v501"), "AddResults")]
    print("объявлений", len(st["ads"]))
    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)


def moderate():
    st = json.load(open(STATE))
    res = call("ads", "moderate", {"SelectionCriteria": {"Ids": [int(i) for i in st["ads"]]}}, "v501")
    print("на модерацию:", sum(1 for x in res["ModerateResults"] if not x.get("Errors")), "ошибки:", [x["Errors"] for x in res["ModerateResults"] if x.get("Errors")])


if __name__ == "__main__":
    {"create": create, "moderate": moderate}[sys.argv[1]]()
