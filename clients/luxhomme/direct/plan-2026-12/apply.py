"""Правки кампаний по плану декабря (README.md, раздел 4), 07.12.2026, после «давай перерабатывать... внеси правки».
usage: python3 -I apply.py strategies | keywords | verify
  strategies : товарная и ретаргетинг на оплату за заказ по цели 703386212 (1 300 ₽ без НДС), лимиты 7 000 и 5 000 ₽;
               бренд 4 000 → 6 000 ₽ в неделю (стратегия и цели без изменений); РСЯ Новый год на паузу
  keywords   : модели без бренда в группы брендовой кампании (раньше их ловил только автотаргетинг)
  verify     : вывести стратегии, состояние и новые фразы
Бэкап до правок: backup_2026-12-07.json. Деньги в API в микроединицах, без НДС."""
import json, sys
sys.path.insert(0, "../ny20-rebuild-2026-12")
from dapi import call, check

BRAND, FEED, RET, RSYA = 716703308, 716703431, 716705252, 716887296
GOAL_ORDER = 703386212  # main: Заказ создан (сервер)
M = 10 ** 6
CPA = 1300

MODELS = {  # группа брендовой кампании → фразы без бренда
    5831919569: ["cleneo pro", "aqvion pro"],            # Моющие пылесосы
    5831919590: ["aerlyn"],                              # Aerlyn
    5831919562: ["ecosteam pro", "sc 100 max"],          # Паровые швабры
    5831920582: ["cremax", "caffio professional"],       # Кофемашины
    5831922563: ["airchef dualpro"],                     # Аэрогрили
}


def upd(cid, bs):
    check(call("campaigns", "update", {"Campaigns": [{"Id": cid, "UnifiedCampaign": {"BiddingStrategy": bs}}]}), "UpdateResults")


def strategies():
    upd(FEED, {"Search": {"BiddingStrategyType": "PAY_FOR_CONVERSION",
                          "PayForConversion": {"Cpa": CPA * M, "GoalId": GOAL_ORDER, "WeeklySpendLimit": 7000 * M, "BudgetType": "WEEKLY_BUDGET"}},
               "Network": {"BiddingStrategyType": "NETWORK_DEFAULT"}})
    print("товарная: оплата за заказ 703386212, 1 300 ₽, 7 000 ₽ в неделю")
    upd(RET, {"Search": {"BiddingStrategyType": "SERVING_OFF"},
              "Network": {"BiddingStrategyType": "PAY_FOR_CONVERSION",
                          "PayForConversion": {"Cpa": CPA * M, "GoalId": GOAL_ORDER, "WeeklySpendLimit": 5000 * M, "BudgetType": "WEEKLY_BUDGET"}}})
    print("ретаргетинг: оплата за заказ 703386212, 1 300 ₽, 5 000 ₽ в неделю")
    upd(BRAND, {"Search": {"BiddingStrategyType": "AVERAGE_CPA_MULTIPLE_GOALS",
                           "AverageCpaMultipleGoals": {"WeeklySpendLimit": 6000 * M, "BudgetType": "WEEKLY_BUDGET"}},
                "Network": {"BiddingStrategyType": "SERVING_OFF"}})
    print("бренд: 6 000 ₽ в неделю")
    check(call("campaigns", "suspend", {"SelectionCriteria": {"Ids": [RSYA]}}), "SuspendResults")
    print("РСЯ Новый год: пауза")


def keywords():
    have = {k["Keyword"].lower() for k in call("keywords", "get", {"SelectionCriteria": {"CampaignIds": [BRAND]},
                                                                   "FieldNames": ["Keyword"]}, v="v5")["Keywords"]}
    items = [(g, p) for g, ps in MODELS.items() for p in ps if p not in have]
    if not items:
        print("все фразы уже есть"); return
    res = call("keywords", "add", {"Keywords": [{"AdGroupId": g, "Keyword": p} for g, p in items]}, v="v5")
    for (g, p), x in zip(items, res["AddResults"]):
        print(" ", g, p, "→", x.get("Id") or x.get("Errors"), [w.get("Message") for w in x.get("Warnings", [])])


def verify():
    for c in call("campaigns", "get", {"SelectionCriteria": {"Ids": [BRAND, FEED, RET, RSYA]}, "FieldNames": ["Id", "Name", "State"],
                                       "UnifiedCampaignFieldNames": ["BiddingStrategy"]})["Campaigns"]:
        bs = c["UnifiedCampaign"]["BiddingStrategy"]
        print(c["Id"], c["State"], c["Name"])
        for side in ("Search", "Network"):
            s = bs[side]; t = s["BiddingStrategyType"]
            p = next((v for k, v in s.items() if k != "BiddingStrategyType" and isinstance(v, dict)), None)
            if p:
                p = {k: (v / M if k in ("Cpa", "WeeklySpendLimit", "AverageCpa") and v else v) for k, v in p.items() if k not in ("ExplorationBudget",)}
            print("  ", side, t, p or "")
    kw = call("keywords", "get", {"SelectionCriteria": {"CampaignIds": [BRAND]}, "FieldNames": ["AdGroupId", "Keyword", "State", "Status"]}, v="v5")["Keywords"]
    new = {p for ps in MODELS.values() for p in ps}
    for k in kw:
        if k["Keyword"].lower() in new:
            print("  фраза", k["AdGroupId"], k["Keyword"], k["State"], k["Status"])


{"strategies": strategies, "keywords": keywords, "verify": verify}[sys.argv[1]]()
