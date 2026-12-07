"""Загружает обложки статей 07.12 в медиатеку WP (alt и название) и пишет covers.json {номер статьи: {id, url}}.
Уже загруженные (есть в covers.json) пропускает. usage: python3 -I upload_covers.py"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COV = os.path.join(os.path.dirname(HERE), "covers")
API = "https://luxhomme.store/wp-json/wp/v2/media"
C = {
    "01": ("luxhomme-blog-besprovodnoj-pylesos-batareya-cover.jpg",
           "Беспроводной пылесос Aerlyn на настенной зарядной станции и моющий пылесос Aqvion Pro на базе"),
    "02": ("luxhomme-blog-parovaya-shvabra-polza-i-vred-cover.jpg",
           "Паровые швабры Luxhommè EcoSteam Pro и SC-100 Max на кухне, пар над плиткой"),
    "03": ("luxhomme-blog-vibroplatforma-dlya-pohudeniya-cover.jpg",
           "Виброплатформы uFit 2D Pro и uFit 2D Standard на коврике для домашней тренировки"),
    "04": ("luxhomme-blog-kofemashina-dlya-kapsul-cover.jpg",
           "Кофемашины CoffeeMaker Classic и Caffio Professional, капсулы, чалды и молотый кофе"),
    "05": ("luxhomme-blog-chto-takoe-aerogril-cover.jpg",
           "Аэрогриль AirChef с выдвинутой чашей и аэрогриль AirChef Dual Pro с двумя чашами"),
}
state_f = os.path.join(HERE, "covers.json")
state = json.load(open(state_f)) if os.path.exists(state_f) else {}
for n, (fn, alt) in C.items():
    if n in state:
        continue
    data = open(os.path.join(COV, fn), "rb").read()
    req = urllib.request.Request(API, method="POST", data=data, headers={
        "Content-Type": "image/jpeg", "Content-Disposition": f'attachment; filename="{fn}"'})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    upd = urllib.request.Request(f"{API}/{r['id']}", method="POST", headers={"Content-Type": "application/json"},
                                 data=json.dumps({"alt_text": alt, "title": alt}).encode())
    r2 = json.load(urllib.request.urlopen(upd, timeout=60))
    state[str(int(n))] = {"id": r["id"], "url": r["source_url"], "alt": r2["alt_text"]}
    json.dump(state, open(state_f, "w"), ensure_ascii=False, indent=1)
    print(n, r["id"], r["source_url"])
