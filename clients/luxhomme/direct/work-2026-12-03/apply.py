"""Работа по Директу 03.12.2026 (задачи 2, 3, 5, 9 из ../../tasks/2026-12-03-seo-direct.md).
usage: python3 -I apply.py backup | safe | spend | drr
  safe  : площадки, минус-слова бренда, новые фразы бренда (денег сверх лимитов не тратит)
  spend : РСЯ на оплату за клики (лимит 2 300 ₽ в неделю), ретаргетинг недельный лимит 25 000 ₽
  drr   : ДРР в стратегиях 20 → 16% (решение 03.12: не выше 20% с НДС; Директ считает расход без НДС 22%, 16 × 1,22 = 19,52%)"""
import json, sys
sys.path.insert(0, "../ny20-rebuild-2026-12")
from dapi import call, check

BRAND, FEED, RET, RSYA = 716703308, 716703431, 716705252, 716887296
BRAND_GROUP = 5831919498  # «Бренд»
NEG_BRAND = ["luxmon", "чита", "шилова", "мега техник", "стим люкс"]
NEW_PHRASES = ["люкс хоум", "lux home", "luxehome", "luxehomme", "luxhome", "люксхоум"]


def backup():
    cs = call("campaigns", "get", {"SelectionCriteria": {"Ids": [BRAND, FEED, RET, RSYA]}, "FieldNames": ["Id", "Name", "ExcludedSites", "NegativeKeywords"],
                                   "UnifiedCampaignFieldNames": ["BiddingStrategy"]})["Campaigns"]
    kw = call("keywords", "get", {"SelectionCriteria": {"AdGroupIds": [BRAND_GROUP]}, "FieldNames": ["Id", "Keyword", "State"]}, v="v5")["Keywords"]
    json.dump({"campaigns": cs, "brand_keywords": kw}, open("backup_2026-12-03.json", "w"), ensure_ascii=False, indent=1)
    print("backup: кампаний", len(cs), "фраз бренда", len(kw))


def safe():
    b = json.load(open("backup_2026-12-03.json"))
    games = json.load(open("new_game_placements.json"))
    for c in b["campaigns"]:
        if c["Id"] in (FEED, RET, RSYA):
            cur = c["ExcludedSites"]["Items"] if c.get("ExcludedSites") else []
            low = {x.lower() for x in cur}
            items = cur + [g.lower() for g in games if g.lower() not in low]
            check(call("campaigns", "update", {"Campaigns": [{"Id": c["Id"], "ExcludedSites": {"Items": items}}]}), "UpdateResults")
            print(c["Id"], "исключено площадок", len(cur), "→", len(items))
        if c["Id"] == BRAND:
            cur = c["NegativeKeywords"]["Items"]
            low = {x.lower() for x in cur}
            items = cur + [w for w in NEG_BRAND if w.lower() not in low]
            check(call("campaigns", "update", {"Campaigns": [{"Id": BRAND, "NegativeKeywords": {"Items": items}}]}), "UpdateResults")
            print("бренд минус-слов", len(cur), "→", len(items))
    have = {k["Keyword"].lower() for k in b["brand_keywords"]}
    add = [p for p in NEW_PHRASES if p not in have]
    if add:
        res = call("keywords", "add", {"Keywords": [{"AdGroupId": BRAND_GROUP, "Keyword": p} for p in add]}, v="v5")
        for p, x in zip(add, res["AddResults"]):
            print("  фраза", p, "→", x.get("Id") or x.get("Errors"), [w.get("Message") for w in x.get("Warnings", [])])


def spend():
    check(call("campaigns", "update", {"Campaigns": [{"Id": RSYA, "UnifiedCampaign": {"BiddingStrategy": {
        "Search": {"BiddingStrategyType": "SERVING_OFF"},
        "Network": {"BiddingStrategyType": "WB_MAXIMUM_CONVERSION_RATE",
                    "WbMaximumConversionRate": {"WeeklySpendLimit": 2300 * 10 ** 6, "GoalId": 570909880, "BudgetType": "WEEKLY_BUDGET"}}}}}]}), "UpdateResults")
    print("РСЯ: оплата за клики, максимум конверсий, 2 300 ₽ в неделю")
    check(call("campaigns", "update", {"Campaigns": [{"Id": RET, "UnifiedCampaign": {"BiddingStrategy": {
        "Search": {"BiddingStrategyType": "SERVING_OFF"},
        "Network": {"BiddingStrategyType": "PAY_FOR_CONVERSION_CRR",
                    "PayForConversionCrr": {"Crr": 20, "GoalId": 570909880, "WeeklySpendLimit": 25000 * 10 ** 6, "BudgetType": "WEEKLY_BUDGET"}}}}}]}), "UpdateResults")
    print("ретаргетинг: недельный лимит 25 000 ₽, ДРР 20% без изменений")


CRR = 16  # целое число процентов; 16,4 API не принимает


def drr():
    check(call("campaigns", "update", {"Campaigns": [{"Id": FEED, "UnifiedCampaign": {"BiddingStrategy": {
        "Search": {"BiddingStrategyType": "PAY_FOR_CONVERSION_CRR",
                   "PayForConversionCrr": {"Crr": CRR, "GoalId": 570909880, "WeeklySpendLimit": 15000 * 10 ** 6, "BudgetType": "WEEKLY_BUDGET"}},
        "Network": {"BiddingStrategyType": "NETWORK_DEFAULT"}}}}]}), "UpdateResults")
    check(call("campaigns", "update", {"Campaigns": [{"Id": RET, "UnifiedCampaign": {"BiddingStrategy": {
        "Search": {"BiddingStrategyType": "SERVING_OFF"},
        "Network": {"BiddingStrategyType": "PAY_FOR_CONVERSION_CRR",
                    "PayForConversionCrr": {"Crr": CRR, "GoalId": 570909880, "WeeklySpendLimit": 25000 * 10 ** 6, "BudgetType": "WEEKLY_BUDGET"}}}}}]}), "UpdateResults")
    for c in call("campaigns", "get", {"SelectionCriteria": {"Ids": [FEED, RET]}, "FieldNames": ["Id", "Name", "State"],
                                       "UnifiedCampaignFieldNames": ["BiddingStrategy"]})["Campaigns"]:
        bs = c["UnifiedCampaign"]["BiddingStrategy"]
        side = bs["Search"] if bs["Search"]["BiddingStrategyType"] == "PAY_FOR_CONVERSION_CRR" else bs["Network"]
        p = side["PayForConversionCrr"]
        print(c["Id"], c["Name"], c["State"], "ДРР", p["Crr"], "цель", p["GoalId"], "лимит", p["WeeklySpendLimit"] // 10 ** 6)


{"backup": backup, "safe": safe, "spend": spend, "drr": drr}[sys.argv[1]]()
