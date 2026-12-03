"""Минус-слова против информационных запросов и чужих магазинов (03.12.2026, по задаче Жанны).
usage: python3 -I minus.py check | apply"""
import csv, json, re, sys
sys.path.insert(0, "../ny20-rebuild-2026-12")
from dapi import call, check

INFO = ["!как", "!чем", "!какой", "!какая", "!какое", "!какие", "!какую", "!или", "!что !такое", "!что !это", "!для !чего", "!что !лучше",
        "лучший", "рейтинг", "топ", "обзор", "сравнение", "отличие", "разница", "вред", "вредный", "польза", "своими руками", "рецепт",
        "видео", "форум", "схема", "почему", "зачем", "можно ли", "руководство", "не работает", "ошибка"]
SHOPS = ["м видео", "мвидео", "эльдорадо", "днс", "dns", "ситилинк", "мегамаркет", "ozon", "озон", "wildberries", "вайлдберриз", "яндекс маркет"]
ADD = {716703431: [w for w in INFO if w != "лучший"] + SHOPS,  # товарная: «лучший» оставляем, по нему был заказ 25.11–02.12
       716703308: ["!или", "!что !такое", "!что !за", "!чей", "производитель", "рейтинг", "топ", "лучший", "сравнение", "вред", "польза",
                   "эльдорадо", "днс", "dns", "ситилинк", "мегамаркет"]}  # бренд: Ozon и WB не исключаем, это брендовый спрос с намерением купить


def rx(w):  # грубая проверка совпадения минус-слова с запросом (по началу слова)
    parts = [p.lstrip("!") for p in w.split()]
    return re.compile(r"(?<![а-яa-z])" + r".*(?<![а-яa-z])".join(re.escape(p[:max(3, len(p) - 2)]) for p in parts), re.I)


if sys.argv[1] == "check":
    rows = list(csv.DictReader(open("queries_2026-11-17_12-02.tsv", encoding="utf-8"), delimiter="\t"))
    for cid, words in ADD.items():
        hit = [r for r in rows if r["CampaignId"] == str(cid) and r["Conversions_570909880_AUTO"] not in ("--", "") and any(rx(w).search(r["Query"].lower()) for w in words)]
        print(cid, "запросы с заказами, которые отрежем:", [(r["Query"], r["Conversions_570909880_AUTO"]) for r in hit])
        cl = sum(int(r["Clicks"]) for r in rows if r["CampaignId"] == str(cid) and any(rx(w).search(r["Query"].lower()) for w in words))
        tot = sum(int(r["Clicks"]) for r in rows if r["CampaignId"] == str(cid))
        print("   клики 25.11–02.12 под новые минус-слова:", cl, "из", tot)
elif sys.argv[1] == "apply":
    cur = {c["Id"]: c["NegativeKeywords"]["Items"] if c.get("NegativeKeywords") else [] for c in
           call("campaigns", "get", {"SelectionCriteria": {"Ids": list(ADD)}, "FieldNames": ["Id", "NegativeKeywords"]})["Campaigns"]}
    json.dump(cur, open("negatives_backup_2026-12-03.json", "w"), ensure_ascii=False, indent=1)
    for cid, words in ADD.items():
        low = {x.lower() for x in cur[cid]}
        items = cur[cid] + [w for w in words if w.lower() not in low]
        check(call("campaigns", "update", {"Campaigns": [{"Id": cid, "NegativeKeywords": {"Items": items}}]}), "UpdateResults")
        print(cid, "было", len(cur[cid]), "стало", len(items))
