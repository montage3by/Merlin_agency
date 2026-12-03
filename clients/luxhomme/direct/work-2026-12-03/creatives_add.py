"""Креативы NEWYEAR20 1:1 и 3:4 (v2, согласованы Ираклием 03.12) в объявления ретаргетинга 716705252 и РСЯ 716887296.
К каждому объявлению добавляются квадрат и вертикаль той же темы, что и его картинка 16:9.
usage: python3 -I creatives_add.py"""
import base64, json, sys
sys.path.insert(0, "../ny20-rebuild-2026-12")
from dapi import call, check

CAMPS = [716705252, 716887296]
DIR = "../rsya-ny20-2026-12/creatives/"
WIDE = {"P8n1iAMHiK1cGcLGmJoQVA": "general", "pp81g-DyS2MvpB09nqB2LQ": "airgrill", "k-RU4mbuevo5WGuoDsAVhA": "coffee",
        "BD-mL8vY1TjdkDIAW1f56g": "vacuum", "_qg-X0FlVcKVbBbf2FDZdg": "mop"}
SIZES = ["1080x1080", "1080x1440"]


def get_ads():
    return call("ads", "get", {"SelectionCriteria": {"CampaignIds": CAMPS}, "FieldNames": ["Id", "CampaignId", "AdGroupId", "State", "Status"],
                               "ResponsiveAdFieldNames": ["AdImages"]})["Ads"]


ads = get_ads()
json.dump(ads, open("creatives_backup_2026-12-03.json", "w"), ensure_ascii=False, indent=1)

# загрузка 10 картинок
new = {}
items = []
for theme in sorted(set(WIDE.values())):
    for size in SIZES:
        data = base64.b64encode(open(f"{DIR}{theme}_{size}_v2.jpg", "rb").read()).decode()
        items.append({"ImageData": data, "Name": f"lux_ny20_{theme}_{size}_v2"})
res = call("adimages", "add", {"AdImages": items}, v="v5")["AddResults"]
for it, r in zip(items, res):
    if r.get("Errors"):
        raise SystemExit(f"{it['Name']}: {r['Errors']}")
    theme, size = it["Name"].split("_")[2:4]
    new[(theme, size)] = r["AdImageHash"]
info = {i["AdImageHash"]: i for i in call("adimages", "get", {"SelectionCriteria": {"AdImageHashes": list(new.values())},
                                                               "FieldNames": ["AdImageHash", "Name", "Type"]}, v="v5")["AdImages"]}
for k, h in new.items():
    print("загружено", k, h, info.get(h, {}).get("Type"))

# объявления: 16:9 + 1:1 + 3:4 той же темы
upd = []
for a in ads:
    cur = [i["ImageHash"] for i in (a["ResponsiveAd"].get("AdImages") or {}).get("Items", [])]
    wide = [h for h in cur if h in WIDE]
    if len(wide) != 1:
        print("пропуск", a["Id"], cur); continue
    theme = WIDE[wide[0]]
    upd.append({"Id": a["Id"], "ResponsiveAd": {"AdImageHashes": {"Items": [wide[0], new[(theme, "1080x1080")], new[(theme, "1080x1440")]]}}})
check(call("ads", "update", {"Ads": upd}), "UpdateResults")
print("обновлено объявлений", len(upd))

after = get_ads()
json.dump({"images": {f"{t}_{s}": h for (t, s), h in new.items()}, "ads_after": after}, open("creatives_after_2026-12-03.json", "w"), ensure_ascii=False, indent=1)
for a in after:
    its = (a["ResponsiveAd"].get("AdImages") or {}).get("Items", [])
    print(a["CampaignId"], a["Id"], a["State"], a["Status"], [(i["ImageHash"][:6], i.get("Status")) for i in its])
