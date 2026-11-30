"""Доводка кампании 716887296 после ошибки «не больше 3 комбинаторных объявлений в группе» (30.11):
4 группы по 2–3 объявления, фразы уборки в отдельную группу. Объявления создаются черновиками."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from create_rsya_ny20 import call, ids, ADS, SITELINKS, RETARGET, UTM, S, STATE, HERE

CID, G_RET, G_INT = 716887296, 5834468757, 5834468758
CLEAN = {"паровая швабра купить", "вертикальный пылесос купить", "беспроводной пылесос для дома", "моющий пылесос купить", "виброплатформа купить"}
st = {"campaign_id": CID}
# 1. переименовать группы и добавить две новые
call("adgroups", "update", {"AdGroups": [{"Id": G_RET, "Name": "Ретаргетинг: подарки и кухня"}, {"Id": G_INT, "Name": "Интересы: подарки и кухня"}]}, "v501")
new = [{"Name": "Ретаргетинг: уборка", "CampaignId": CID, "RegionIds": [225], "TrackingParams": UTM},
       {"Name": "Интересы: уборка и форма", "CampaignId": CID, "RegionIds": [225], "TrackingParams": UTM}]
g_ret2, g_int2 = ids(call("adgroups", "add", {"AdGroups": new}, "v501"), "AddResults")
st["groups"] = {"Ретаргетинг: подарки и кухня": G_RET, "Ретаргетинг: уборка": g_ret2, "Интересы: подарки и кухня": G_INT, "Интересы: уборка и форма": g_int2}
print("группы", st["groups"])
# 2. аудитории во вторую группу ретаргетинга
ids(call("audiencetargets", "add", {"AudienceTargets": [{"AdGroupId": g_ret2, "RetargetingListId": r} for r in RETARGET]}), "AddResults")
# 3. фразы уборки: удалить из первой группы интересов, добавить во вторую
kws = call("keywords", "get", {"SelectionCriteria": {"AdGroupIds": [G_INT]}, "FieldNames": ["Id", "Keyword"]})["Keywords"]
drop = [k["Id"] for k in kws if k["Keyword"] in CLEAN]
res = call("keywords", "delete", {"SelectionCriteria": {"Ids": drop}})
assert all(not x.get("Errors") for x in res["DeleteResults"]), res
ids(call("keywords", "add", {"Keywords": [{"AdGroupId": g_int2, "Keyword": k} for k in sorted(CLEAN)]}), "AddResults")
print("фразы: удалено", len(drop), "из", len(kws), "перенесено в «уборку»")
# 4. быстрые ссылки и уточнение (Директ возвращает id существующего, если такой уже создан)
st["sitelink_set"] = ids(call("sitelinks", "add", {"SitelinksSets": [{"Sitelinks": [{"Title": t, "Href": S + h, "Description": d} for t, h, d in SITELINKS]}]}), "AddResults")[0]
st["callout_new"] = ids(call("adextensions", "add", {"AdExtensions": [{"Callout": {"CalloutText": "Промокод NEWYEAR20"}}]}), "AddResults")[0]
callouts = [45316992, 45316999, st["callout_new"]]
# 5. картинки (уже загружены, хеши из первого запуска)
st["images"] = {"general": "P8n1iAMHiK1cGcLGmJoQVA", "airgrill": "pp81g-DyS2MvpB09nqB2LQ", "coffee": "k-RU4mbuevo5WGuoDsAVhA",
                "mop": "_qg-X0FlVcKVbBbf2FDZdg", "vacuum": "BD-mL8vY1TjdkDIAW1f56g"}
A = {a[0]: a for a in ADS}
plan = [(G_RET, ["general", "airgrill", "coffee"], 4), (g_ret2, ["mop", "vacuum"], 4),
        (G_INT, ["general", "airgrill", "coffee"], 3), (g_int2, ["mop", "vacuum", "general"], 3)]
ads = []
for g, keys, ti in plan:
    for k in keys:
        a = A[k]
        ads.append({"AdGroupId": g, "TextAd": {"Title": a[1], "Title2": a[2], "Text": a[ti], "Href": S + a[5], "Mobile": "NO",
                                               "AdImageHash": st["images"][k], "SitelinkSetId": st["sitelink_set"], "AdExtensionIds": callouts}})
st["ads"] = [str(i) for i in ids(call("ads", "add", {"Ads": ads}, "v501"), "AddResults")]
print("объявлений", len(st["ads"]), "| быстрые ссылки", st["sitelink_set"], "| уточнение", st["callout_new"])
json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)
