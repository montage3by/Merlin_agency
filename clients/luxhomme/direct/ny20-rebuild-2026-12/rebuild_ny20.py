"""Пересборка кампаний после Чёрной пятницы под NEWYEAR20 (01.12.2026): бренд 716703308, товарная 716703431,
ретаргетинг 716705252, РСЯ 716887296. Тексты без дедлайна, картинки из новогодних креативов 16:9.
Фид 4127969 пересобирается отдельно: scripts/build_feed_from_store.py (6 SKU, sales_notes NEWYEAR20).
usage: python3 -I rebuild_ny20.py dry|prepare|launch
  dry      проверяет длины и печатает тексты
  prepare  тексты, картинки, ссылки, уточнения, новая группа покупателей, модерация; денег не тратит
  launch   даты окончания, недельные бюджеты, пауза ретаргетинга внутри РСЯ; только после «да» клиента"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dapi import call, check

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")
S = "https://luxhomme.store"
BRAND, FEED, RET, RSYA = 716703308, 716703431, 716705252, 716887296
IMG = {"general": "P8n1iAMHiK1cGcLGmJoQVA", "airgrill": "pp81g-DyS2MvpB09nqB2LQ", "coffee": "k-RU4mbuevo5WGuoDsAVhA",
       "mop": "_qg-X0FlVcKVbBbf2FDZdg", "vacuum": "BD-mL8vY1TjdkDIAW1f56g"}
CALLOUTS_OLD, CALLOUT_NY = 45317001, 45539988  # «Промокод BLACK20» -> «Промокод NEWYEAR20»
WEEKLY = {BRAND: 4000, FEED: 15000, RET: 15000}  # ₽ в неделю; РСЯ остаётся 2 300 ₽
SITELINKS = [("Весь каталог −20%", "/catalog", "Скидка 20% на весь заказ по промокоду NEWYEAR20."),
             ("Кофемашины", "/catalog/kofemashiny", "Выберите свою модель. NEWYEAR20: −20% на весь заказ."),
             ("Аэрогрили", "/catalog/aerogrili", "AirChef и Dual Pro. NEWYEAR20: −20% на весь заказ."),
             ("Моющие пылесосы", "/catalog/moyushchie-pylesosy", "Для пола и мягкой мебели. −20% с NEWYEAR20."),
             ("Паровые швабры", "/catalog/parovye-shvabry", "Выберите модель. Скидка 20% с NEWYEAR20."),
             ("Доставка", "/delivery", "Посмотрите способы, стоимость и сроки доставки.")]

# бренд: id -> (заголовок, текст, картинка или None, ссылка)
BRAND_ADS = {
    1928016065478602143: ("Luxhommè: официальный магазин техники", "Новый год в Luxhommè: −20% на всю технику по промокоду NEWYEAR20.", "general", "/catalog"),
    1928016065478602144: ("Техника Luxhommè со скидкой 20%", "Кофемашины, аэрогрили, пылесосы и паровые швабры. Промокод NEWYEAR20: −20%.", "general", "/catalog"),
    1928016072996139264: ("Паровые швабры Luxhommè со скидкой 20%", "EcoSteam Pro и SC-100 Max моют пол паром без химии. −20% по NEWYEAR20.", "mop", "/catalog/parovye-shvabry"),
    1928016080510895331: ("Моющие пылесосы Luxhommè: скидка 20%", "Cleneo Pro и Aqvion Pro для пола, ковров и мебели. −20% по NEWYEAR20.", "general", "/catalog/moyushchie-pylesosy"),
    1928016086954545788: ("Пылесос Luxhommè Aerlyn со скидкой 20%", "Беспроводной вертикальный, сухая и влажная уборка. −20% по NEWYEAR20.", "vacuum", "/products/vertikalnyj-suhoj-pylesos-aerlyn"),
    1928016095542164084: ("Кофемашины Luxhommè со скидкой 20%", "CoffeeMaker Classic, Caffio Professional и CremaX. −20% по NEWYEAR20.", "coffee", "/catalog/kofemashiny"),
    1928016141713380632: ("Аэрогрили Luxhommè AirChef: скидка 20%", "AirChef 5,5 л и Dual Pro с двумя чашами. −20% по промокоду NEWYEAR20.", "airgrill", "/catalog/aerogrili"),
    1928016114870427315: ("Виброплатформы Luxhommè uFit: скидка 20%", "uFit 2D и 3D Max для тренировок дома. −20% по промокоду NEWYEAR20.", "general", "/catalog"),
    1928016122385396097: ("Робот-мойщик окон Luxhommè uClean Max", "Моет окна сам, по командам с пульта или из приложения. −20% по NEWYEAR20.", None, "/products/window"),
}
# ретаргетинг: варианты объявлений
R = {
    "general": ("Новый год в Luxhommè: −20% на всё", "Вы смотрели технику Luxhommè. Промокод NEWYEAR20: −20% на весь заказ.", "general", "/catalog"),
    "airgrill": ("Аэрогриль AirChef Dual Pro: −20% по NEWYEAR20", "Две чаши на 7 и 5 литров, 18 программ. NEWYEAR20: −20% на весь заказ.", "airgrill", "/products/airgrill-dual-pro"),
    "coffee": ("Кофемашины Luxhommè: −20% по NEWYEAR20", "CoffeeMaker Classic, Caffio Professional и CremaX. Промокод NEWYEAR20: −20%.", "coffee", "/catalog/kofemashiny"),
    "vacuum": ("Пылесос Aerlyn: −20% по промокоду NEWYEAR20", "Беспроводной, до 60 минут работы. NEWYEAR20: −20% на весь заказ.", "vacuum", "/products/vertikalnyj-suhoj-pylesos-aerlyn"),
    "mop": ("Паровые швабры Luxhommè: −20% по NEWYEAR20", "Пол, мебель и одежда паром без химии. NEWYEAR20: −20% на весь заказ.", "mop", "/catalog/parovye-shvabry"),
    "gift": ("Подарки к Новому году: −20% в Luxhommè", "Подарки близким к Новому году. Промокод NEWYEAR20: −20% на весь заказ.", "general", "/catalog"),
}
RET_ADS = {  # в каждой группе: общий, аэрогриль и третий товар по очереди
    1928018705810119467: "general", 1928018705810119468: "airgrill", 1928018705810119469: "coffee",   # корзина и оформление
    1928018745539221672: "general", 1928018745539221673: "vacuum", 1928018745539221674: "airgrill",   # 14 дней
    1928018754128355801: "general", 1928018754128355802: "coffee", 1928018754128355803: "mop",        # 540 дней
}
RET_GROUP_CART = 5831945188
RET_ADD_TO_CART = 37151073  # «Добавили в корзину, не купили» (90 дней)
BUYERS = 43347734  # «Текущие покупатели» (365 дней)
BUYERS_ADS = ["gift", "airgrill", "coffee"]
FEED_AD, FEED_GROUP = 1928016207213280073, 5831926111
FEED_TEXT = "Новый год: −20% на весь заказ по промокоду NEWYEAR20."
RSYA_RET_GROUPS = [5834468757, 5834469060]  # ретаргетинг внутри РСЯ: останавливаем, аудитории теперь в 716705252
BRAND_NEG = ["wishmaster", "леон", "al ko"]


def lengths():
    for t, x, *_ in list(BRAND_ADS.values()) + list(R.values()):
        assert len(t) <= 56 and len(x) <= 81 and "—" not in t + x and "до 31" not in x and "BLACK" not in t + x, (t, len(t), x, len(x))
    for t, h, d in SITELINKS:
        assert len(t) <= 30 and len(d) <= 60 and "до 31" not in d, (t, d)
    assert len(FEED_TEXT) <= 81


def rsya_texts():
    ads = call("ads", "get", {"SelectionCriteria": {"CampaignIds": [RSYA]}, "FieldNames": ["Id", "AdGroupId"], "ResponsiveAdFieldNames": ["Texts"]})["Ads"]
    out = {}
    for a in ads:
        t = a["ResponsiveAd"]["Texts"][0]["Text"]
        out[a["Id"]] = (a["AdGroupId"], t.replace(" до 31.12.", "."))
    return out


def responsive(aid, title, text, img, href, sl):
    ra = {"Titles": [title], "Texts": [text], "Href": S + href, "SitelinkSetId": sl,
          "CalloutSetting": {"AdExtensions": [{"AdExtensionId": x, "Operation": "SET"} for x in (45316992, 45316999, CALLOUT_NY)]}}
    if img:
        ra["AdImageHashes"] = {"Items": [IMG[img]]}
    return {"Id": aid, "ResponsiveAd": ra}


def launch():
    """Тратит деньги: даты окончания, недельные бюджеты, пауза ретаргетинга внутри РСЯ. Только после «да» клиента."""
    st = json.load(open(STATE))
    crr = lambda w: {"BiddingStrategyType": "PAY_FOR_CONVERSION_CRR", "PayForConversionCrr": {"Crr": 20, "GoalId": 570909880, "WeeklySpendLimit": w * 10 ** 6, "BudgetType": "WEEKLY_BUDGET", "CustomPeriodBudget": None}}
    neg = call("campaigns", "get", {"SelectionCriteria": {"Ids": [BRAND]}, "FieldNames": ["NegativeKeywords"]})["Campaigns"][0]["NegativeKeywords"]["Items"]
    camps = [
        {"Id": BRAND, "EndDate": None, "NegativeKeywords": {"Items": sorted(set(neg + BRAND_NEG))},
         "UnifiedCampaign": {"BiddingStrategy": {"Search": {"BiddingStrategyType": "AVERAGE_CPA_MULTIPLE_GOALS",
                                                            "AverageCpaMultipleGoals": {"WeeklySpendLimit": WEEKLY[BRAND] * 10 ** 6, "BudgetType": "WEEKLY_BUDGET", "CustomPeriodBudget": None}},
                                                 "Network": {"BiddingStrategyType": "SERVING_OFF"}}}},
        {"Id": FEED, "EndDate": None, "UnifiedCampaign": {"BiddingStrategy": {"Search": crr(WEEKLY[FEED]), "Network": {"BiddingStrategyType": "NETWORK_DEFAULT"}}}},
        {"Id": RET, "EndDate": None, "UnifiedCampaign": {"BiddingStrategy": {"Search": {"BiddingStrategyType": "SERVING_OFF"}, "Network": crr(WEEKLY[RET])}}},
        {"Id": RSYA, "EndDate": None},
    ]
    for c in camps:  # по одной, чтобы ошибка стратегии одной кампании не скрывала остальные
        check(call("campaigns", "update", {"Campaigns": [c]}), "UpdateResults")
        print("кампания запущена без даты окончания:", c["Id"], WEEKLY.get(c["Id"], "бюджет без изменений"))
    res = call("ads", "suspend", {"SelectionCriteria": {"Ids": st["rsya_ret_ads"]}})
    print("РСЯ: пауза групп ретаргетинга", len(st["rsya_ret_ads"]), [x.get("Errors") for x in res["SuspendResults"] if x.get("Errors")])
    for c in call("campaigns", "get", {"SelectionCriteria": {"Ids": [BRAND, FEED, RET, RSYA]}, "FieldNames": ["Id", "Name", "State", "Status", "EndDate"]})["Campaigns"]:
        print(c)


def prepare():
    """Денег не тратит: тексты, картинки, быстрые ссылки, уточнения, названия, новая группа. Кампании ЧП остаются ENDED."""
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    # 1. быстрые ссылки без дедлайна и без UTM: метки дописывает TrackingParams кампании или группы
    if "sitelink_set" not in st:
        st["sitelink_set"] = check(call("sitelinks", "add", {"SitelinksSets": [{"Sitelinks": [{"Title": t, "Href": S + h, "Description": d} for t, h, d in SITELINKS]}]}, "v5"), "AddResults")[0]
    sl = st["sitelink_set"]
    print("быстрые ссылки:", sl)
    # 2. названия и метки без ЧП
    for c in [{"Id": FEED, "Name": "ЕПК | Сайт | Товарная фид | NEWYEAR20 | 6 SKU",
               "UnifiedCampaign": {"TrackingParams": "utm_source=yandex&utm_medium=cpc&utm_campaign=lux_feed_ny20_{campaign_id}&utm_content={ad_id}_{source_type}&utm_term={keyword}"}},
              {"Id": RET, "Name": "ЕПК | Сайт | Ретаргетинг РСЯ | NEWYEAR20",
               "UnifiedCampaign": {"TrackingParams": "utm_source=yandex&utm_medium=cpc&utm_campaign=lux_retarget_ny20_{campaign_id}&utm_content={ad_id}_{source_type}"}}]:
        check(call("campaigns", "update", {"Campaigns": [c]}), "UpdateResults")
    print("названия и UTM обновлены")
    # 3. объявления бренда и ретаргетинга
    upd = [responsive(aid, *v, sl) for aid, v in BRAND_ADS.items()] + [responsive(aid, *R[k], sl) for aid, k in RET_ADS.items()]
    check(call("ads", "update", {"Ads": upd}), "UpdateResults")
    print("бренд и ретаргетинг: обновлено", len(upd))
    # 4. товарная: текст по умолчанию и название группы
    check(call("ads", "update", {"Ads": [{"Id": FEED_AD, "ShoppingAd": {"DefaultTexts": [FEED_TEXT]}}]}), "UpdateResults")
    check(call("adgroups", "update", {"AdGroups": [{"Id": FEED_GROUP, "Name": "6 SKU: кофемашины, AirChef Dual Pro, Aerlyn, Cleneo Pro"}]}), "UpdateResults")
    print("товарная: текст и группа")
    # 5. РСЯ: тексты без «до 31.12», новые быстрые ссылки (пауза групп ретаргетинга внутри РСЯ в launch)
    rs = rsya_texts()
    check(call("ads", "update", {"Ads": [{"Id": aid, "ResponsiveAd": {"Texts": [t], "SitelinkSetId": sl}} for aid, (g, t) in rs.items()]}), "UpdateResults")
    st["rsya_ret_ads"] = [aid for aid, (g, t) in rs.items() if g in RSYA_RET_GROUPS]
    print("РСЯ: тексты", len(rs))
    # 6. ретаргетинг: аудитория «Добавили в корзину» в корзинную группу, новая группа «Покупатели за год»
    if "added_target" not in st:
        st["added_target"] = check(call("audiencetargets", "add", {"AudienceTargets": [{"AdGroupId": RET_GROUP_CART, "RetargetingListId": RET_ADD_TO_CART}]}, "v5"), "AddResults")[0]
    if "buyers_group" not in st:
        st["buyers_group"] = check(call("adgroups", "add", {"AdGroups": [{"Name": "Покупатели за год: подарки к Новому году", "CampaignId": RET, "RegionIds": [225]}]}), "AddResults")[0]
        check(call("audiencetargets", "add", {"AudienceTargets": [{"AdGroupId": st["buyers_group"], "RetargetingListId": BUYERS}]}, "v5"), "AddResults")
    if "buyers_ads" not in st:
        ads = [{"AdGroupId": st["buyers_group"], "TextAd": {"Title": R[k][0], "Text": R[k][1], "Href": S + R[k][3], "Mobile": "NO", "AdImageHash": IMG[R[k][2]],
                                                            "SitelinkSetId": sl, "AdExtensionIds": [45316992, 45316999, CALLOUT_NY]}} for k in BUYERS_ADS]
        st["buyers_ads"] = [str(i) for i in check(call("ads", "add", {"Ads": ads}), "AddResults")]
    print("ретаргетинг: аудитория", st["added_target"], "| группа покупателей", st["buyers_group"], st["buyers_ads"])
    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)
    # 7. модерация: новые объявления и все изменённые (уже отправленные Директ пропустит с предупреждением)
    mod = st["buyers_ads"] + [str(i) for i in list(BRAND_ADS) + list(RET_ADS) + [FEED_AD]] + [str(i) for i in rs]
    res = call("ads", "moderate", {"SelectionCriteria": {"Ids": mod}})
    errs = [(x.get("Id"), x["Errors"][0].get("Details") or x["Errors"][0].get("Message")) for x in res["ModerateResults"] if x.get("Errors")]
    print("на модерацию:", len(mod) - len(errs), "| не отправлены (уже на модерации или приняты):", len(errs), errs[:3])
    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    lengths()
    if sys.argv[1:] == ["prepare"]:
        prepare()
    elif sys.argv[1:] == ["launch"]:
        launch()
    else:
        for aid, v in BRAND_ADS.items(): print("бренд", aid, v)
        for aid, k in RET_ADS.items(): print("ретаргетинг", aid, R[k])
        for aid, (g, t) in rsya_texts().items(): print("РСЯ", aid, g, t)
