"""Загружает обложки статей декабря (01–05 от 07.12, 06–10 от 08.12, 11–15 от 09.12, рейтинги 16–17 от 10.12, подарочные 21–25 от 14.12) в медиатеку WP (alt и название) и пишет covers.json {номер статьи: {id, url}}.
Уже загруженные (есть в covers.json) пропускает. usage: python3 -I upload_covers.py"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COV = os.path.join(os.path.dirname(HERE), "covers")
API = "https://luxhomme.store/wp-json/wp/v2/media"
C = {
    "42": ("luxhomme-blog-kak-vybrat-pogruzhnoj-blender-cover.jpg",
           "Погружной блендер Luxhommè MixChef 4 в 1 со смузи, измельчителем и венчиком на кухне"),
    "43": ("luxhomme-blog-blender-ili-kuhonnyj-kombajn-cover.jpg",
           "Блендер Luxhommè MixChef Pro 8 в 1 с чашей-комбайном и нашинкованными капустой и морковью"),
    "44": ("luxhomme-blog-legkij-besprovodnoj-pylesos-cover.jpg",
           "Беспроводной пылесос Luxhommè VacFlow с подсветкой щётки в прихожей"),
    "45": ("luxhomme-blog-moyushhij-pylesos-dlya-doma-s-detmi-cover.jpg",
           "Моющий пылесос Luxhommè Lunaris в гостиной, где спит собака"),
    "46": ("luxhomme-blog-uborka-posle-prazdnikov-cover.jpg",
           "Беспроводной пылесос Luxhommè VacFlow собирает хвою и конфетти после праздника"),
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
    "06": ("luxhomme-blog-kak-myt-poly-moyushhim-pylesosom-cover.jpg",
           "Моющий пылесос Aqvion Pro моет плиточный пол на светлой кухне"),
    "07": ("luxhomme-blog-cena-kofemashiny-cover.jpg",
           "Кофемашины CoffeeMaker Classic и Caffio Professional на столешнице, эспрессо и капучино"),
    "08": ("luxhomme-blog-chto-podarit-zhene-cover.jpg",
           "Кофемашина Caffio Professional и аэрогриль AirChef Dual Pro среди новогодних подарков"),
    "09": ("luxhomme-blog-besprovodnoj-moyushhij-pylesos-cover.jpg",
           "Моющий пылесос Aqvion Pro на зарядной базе и моющий пылесос Cleneo Pro в гостиной"),
    "10": ("luxhomme-blog-cena-aerogrilya-cover.jpg",
           "Аэрогрили AirChef и AirChef Dual Pro с готовой едой на кухонном острове"),
    "11": ("luxhomme-blog-kofemashina-dlya-ofisa-cover.jpg",
           "Кофемашины Caffio Professional и CoffeeMaker Classic на кухне в офисе, рядом кружки"),
    "12": ("luxhomme-blog-paroochistitel-ili-parovaya-shvabra-cover.jpg",
           "Паровые швабры EcoSteam Pro и SC-100 Max в светлой ванной с плиткой"),
    "13": ("luxhomme-blog-vertikalnyj-ili-obychnyj-pylesos-cover.jpg",
           "Беспроводной вертикальный пылесос Aerlyn в гостиной у дивана"),
    "14": ("luxhomme-blog-parovaya-shvabra-sborka-i-nasadki-cover.jpg",
           "Паровая швабра EcoSteam Pro в разобранном виде и насадки, разложенные на полу"),
    "15": ("luxhomme-blog-programmy-aerogrilya-cover.jpg",
           "Аэрогриль AirChef Dual Pro и блюда по программам: картофель, крылышки, рыба, овощи, выпечка"),
    "16": ("luxhomme-blog-kapsulnye-kofemashiny-rejting-cover.jpg",
           "Капсульная кофемашина CoffeeMaker Classic на столике у окна, рядом чашка эспрессо"),
    "17": ("luxhomme-blog-rozhkovye-kofemashiny-rejting-cover.jpg",
           "Рожковая кофемашина Caffio Professional на буфете в столовой, две чашки капучино"),
    "21": ("luxhomme-blog-chto-podarit-muzhu-cover.jpg",
           "Кофемашина Caffio Professional на тёмной деревянной столешнице, рядом подарок, шарф, перчатки и ключ от машины"),
    "22": ("luxhomme-blog-chto-podarit-roditelyam-cover.jpg",
           "Аэрогриль AirChef на обеденном столе и робот-мойщик окон uClean Max на зимнем окне"),
    "23": ("luxhomme-blog-aerogril-v-podarok-cover.jpg",
           "Аэрогриль AirChef Dual Pro с оливковой лентой и открыткой на кухонной столешнице"),
    "24": ("luxhomme-blog-poleznye-podarki-dlya-doma-cover.jpg",
           "Кофемашина CoffeeMaker Classic, аэрогриль AirChef и моющий пылесос Aqvion Pro среди новогодних подарков"),
    "25": ("luxhomme-blog-podarok-na-novosele-cover.jpg",
           "Моющий пылесос Aqvion Pro и кофемашина CoffeeMaker Classic в новой квартире среди коробок для переезда"),
    "37": ("luxhomme-blog-moyushhij-pylesos-s-parom-cover.jpg",
           "Компактный моющий пылесос Cleneo Pro чистит диван паром в светлой гостиной"),
    "38": ("luxhomme-blog-pylesos-s-vlazhnoj-uborkoj-cover.jpg",
           "Вертикальный пылесос Aerlyn с салфеткой и моющий пылесос Aqvion Pro на плиточном полу кухни"),
    "39": ("luxhomme-blog-antiprigarnoe-pokrytie-aerogrilya-cover.jpg",
           "Аэрогриль AirChef Dual Pro с выдвинутой чистой чашей, рядом силиконовые щипцы, кисть и губка"),
    "40": ("luxhomme-blog-davlenie-v-kofemashine-cover.jpg",
           "Кофемашина CremaX с кофемолкой наливает эспрессо в две чашки, рядом темпер и рожок с молотым кофе"),
    "41": ("luxhomme-blog-kak-ubrat-pyatna-posle-prazdnika-cover.jpg",
           "Моющий пылесос Cleneo Pro у пятна от вина на ковре в гостиной после Нового года"),
}
state_f = os.path.join(HERE, "covers.json")
state = json.load(open(state_f)) if os.path.exists(state_f) else {}
for n, (fn, alt) in C.items():
    if str(int(n)) in state or not os.path.exists(os.path.join(COV, fn)):
        continue  # уже загружена или файла обложки ещё нет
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
