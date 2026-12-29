"""Вёрстка статей декабря в WordPress: HTML-исходник статьи (../0X_*.html) -> блоки lux_blog в фирменном стиле, как статьи ноября.
Служебная таблица исходника не публикуется. Цены в таблицах («Цена ...») и в блоке «Если коротко» берутся из каталога в момент сборки.
Строка про NEWYEAR20 превращается в тёмный блок с промокодом перед «Частыми вопросами»: 01.01 убрать (promo=False) и пересобрать.
Строки таблиц с пустой ячейкой не выводятся (нет данных на сайте).

usage: python3 -I build_posts.py <1-25|all> [--draft]
Без --draft только собирает post_0X.json. С --draft создаёт или обновляет черновик (status draft). Никогда не публикует."""
import html as H
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, "..", "2026-11", "wp"))
from lux_blog import Doc, P, S, INK, NY, catalog, rub, save_draft, check  # noqa: E402

AER, AQV = "vertikalnyj-suhoj-pylesos-aerlyn", "vertikalnyj-moyushhij-pylesos-aqvion-pro"
ECO, SC = "ecosteam-pro", "sc-100"
S2, PRO, D3 = "ufit-2d", "ufit-2d-ems", "vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg"
COF, CAF = "coffee", "caffio-professional"
AIR, DUAL = "airgrill", "airgrill-dual-pro"
CLN = "kompaktnyj-moyushhij-pylesos-cleneo-pro"
WIN, AST = "window", "steamly-pro"
LUN, VAC = "pylesos-vertikalnyj-besprovodnoj-moyushhij-s-samoochistkoj-wh-lunaris", "vertikalnyj-besprovodnoj-suhoj-pylesos-vacflow-black"
MIXP, MIX = "blender-pogruzhnoj-s-chashej-i-nasadkami-8v1-mixchef-pro", "blender-pogruzhnoj-s-chashej-i-nasadkami-4v1-mixchef"

# Тексты карточек сверены с описаниями товаров на сайте 07.12 и с текстами статей.
P.update({
    AER: ("Вертикальный пылесос Aerlyn",
          "Беспроводной, всасывание до 35 кПа, до 60 минут работы, режимы ECO, FLOOR, CARPET, TURBO и авторежим. "
          "Дисплей показывает заряд и оставшееся время, хранится на настенной зарядке.",
          "убирает каждый день и держит питомцев", P[AER][3]),
    AQV: ("Моющий пылесос Aqvion Pro",
          "Беспроводной: пылесосит и моет пол за один проход. Аккумулятор 5 000 мА·ч, до 60 минут работы, "
          "раздельные баки для чистой и грязной воды, самоочистка и сушка щётки на базе.",
          "хочет чистые полы без ведра и тряпки", P[AQV][3]),
    SC: ("Паровая швабра SC-100 Max",
         "Два режима пара, до 150 °C и давление до 5 бар, 23 насадки. "
         "Без трубок становится ручным пароочистителем для плитки, кухни, окон и одежды.",  # 09.12: сверено с характеристиками и FAQ карточки
         "дома разные полы", P[SC][3]),
    COF: ("Кофемашина CoffeeMaker Classic",
          "Капсулы Nespresso и Dolce Gusto, чалды ESE и молотый кофе. Помпа 19 бар, ручной капучинатор, "
          "горячий и холодный кофе, 7 уровней объёма порции.",  # 09.12: на карточке капучинатор ручной, режимов 2 (горячий и холодный)
          "пьёт эспрессо и американо", P[COF][3]),
    AIR: ("Аэрогриль AirChef 5,5 л",
          "12 автоматических программ и ручная настройка, мощность 1 500 Вт, окно в чаше и подсветка. "
          "Чаша на 5,5 литра рассчитана на 2–4 человека.",  # температуру и таймер не пишем: описание и характеристики карточки расходятся; про предварительный нагрев тоже (руководство советует разогрев)
          "готовит на двоих, троих или четверых", P[AIR][3]),
    DUAL: ("Аэрогриль AirChef Dual Pro",
           "Две независимые чаши на 7 и 5 литров: горячее и гарнир одновременно. 18 программ, "
           "синхронизация чаш, напоминание перевернуть, мощность 3 200 Вт.",  # 09.12: 30–220 °C на карточке, 60–200 °C в руководстве, диапазон не пишем
           "готовит на всю семью", P[DUAL][3]),
    # 29.12: новинки, тексты по карточкам 28.12
    LUN: ("Моющий пылесос Lunaris",
          "Пылесосит и моет пол за один проход, до 16 000 Па. Раздельные баки на 400 и 500 мл, 23–60 минут работы, "
          "дисплей с подсказками, самоочистка валика на станции. Белый и серый.",
          "дома дети или питомцы", "2026/12/Lunaris-13.png"),
    VAC: ("Пылесос VacFlow",
          "Беспроводной, 2,4 кг, легко становится ручным. До 60 минут в экономичном режиме, турбо до 32 000 Па, "
          "LED-подсветка щётки, моющийся HEPA-фильтр и запасной в комплекте. Чёрный и белый.",
          "убирает каждый день по чуть-чуть", "2026/12/VACFLOW-1.6-1.png"),
    MIXP: ("Блендер MixChef Pro 8 в 1",
           "Блендер и кухонный комбайн: чаша 2 л режет кубиками, шинкует и трёт. 1800 Вт, 15 скоростей и «Турбо», "
           "измельчитель 500 мл, стакан 800 мл.",
           "готовит на всю семью", "2026/12/Blender-MixChef-Pro_1.5.png"),
    MIX: ("Блендер MixChef 4 в 1",
          "Погружная ножка из нержавеющей стали, венчик, насадка для пюре, измельчитель 500 мл и стакан 800 мл. "
          "1800 Вт, 15 скоростей и «Турбо».",
          "варит супы-пюре и смузи", "2026/12/MixChef-13-1.png"),
})

A = {
    1: dict(src="01_besprovodnoj-vertikalnyj-pylesos-batareya.html",
            slug="besprovodnoj-vertikalnyj-pylesos-kak-vybrat-po-bataree",
            anchors=["skolko-minut", "cifry", "rezhimy", "moyushhij", "semnyj-akkumulyator", "prodlit", "sravnenie", "faq"],
            summary=("«До 60 минут» в характеристиках обычно про самый экономичный режим. Выбирайте по тому, как вы убираете, режимам мощности и индикации заряда",
                     [("Сухая уборка, 2 200 мА·ч", "Aerlyn", AER, "sravnenie"), ("Моет и пылесосит, 5 000 мА·ч", "Aqvion Pro", AQV, "sravnenie")]),
            price_cols=[AER, AQV], cards=("sravnenie", [AER, AQV])),
    2: dict(src="02_parovaya-shvabra-polza-i-vred.html",
            slug="parovaya-shvabra-polza-i-vred",
            anchors=["kak-rabotaet", "polza", "vred", "komu-podojdet", "komu-ne-podojdet", "ogranicheniya", "sravnenie", "faq"],
            summary=("Паровая швабра отмывает плитку, швы и жирные пятна без бытовой химии. Но пар подходит не всем покрытиям, а крошки и шерсть он не соберёт",
                     [("Готова через 30 секунд, 22 насадки", "EcoSteam Pro", ECO, "sravnenie"), ("Пар под каждую насадку", "SC-100 Max", SC, "sravnenie")]),
            price_cols=[ECO, SC], cards=("sravnenie", [ECO, SC])),
    3: dict(src="03_vibroplatforma-dlya-pohudeniya.html",
            slug="vibroplatforma-dlya-pohudeniya",
            anchors=["kak-rabotaet", "issledovaniya", "kak-zanimatsya", "chego-ne-zhdat", "vrach", "modeli", "faq", "istochniki"],
            summary=("Сама по себе виброплатформа вес не снимает. Она добавляет нагрузку к упражнениям, а результат дают регулярные занятия, питание и активность в течение дня",
                     [("Чтобы начать дома", "uFit 2D Standard", S2, "modeli")]),  # 17.12: 2D Pro и 3D сняты с сайта
            price_cols=[S2], cards=("modeli", [S2])),
    4: dict(src="04_kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald.html",
            slug="kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald",
            anchors=["formaty", "odna-ili-neskolko", "kofemashiny", "privychki", "stoimost-chashki", "proverit", "faq"],
            summary=("Капсулы разных систем не взаимозаменяемы. Выбирайте машину под кофе, который пьёте, или ту, что работает сразу с несколькими форматами",
                     [("Капсулы, чалды и молотый", "CoffeeMaker Classic", COF, "kofemashiny"),
                      ("Рожковая, автокапучинатор", "Caffio Professional", CAF, "kofemashiny")]),
            price_cols=[COF, CAF], cards=("kofemashiny", [COF, CAF])),
    5: dict(src="05_chto-takoe-aerogril.html",
            slug="chto-takoe-aerogril",
            anchors=["ustrojstvo", "chto-gotovit", "plyusy", "minusy", "sravnenie", "faq"],
            summary=("Аэрогриль готовит горячим воздухом: продукты румянятся, как при жарке, а масла нужно намного меньше. Минусы: ограниченный объём и место на столе",
                     [("Одна чаша, 5,5 л", "AirChef", AIR, "sravnenie"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "sravnenie")]),
            price_cols=[AIR, DUAL], cards=("sravnenie", [AIR, DUAL])),
    # 08.12–09.12: план №6, 7, 9, 10, 11 (№8 uFit уже черновик 5683614 с 30.11)
    6: dict(src="06_kak-myt-poly-moyushhim-pylesosom.html",
            slug="kak-myt-poly-moyushhim-pylesosom",
            anchors=["podgotovka", "poryadok", "rezhimy", "pokrytiya", "oshibki", "uhod", "faq"],
            summary=("Мойте от дальней комнаты к выходу тёплой водой до 60 °C и без лишнего средства. После уборки запустите самоочистку и вымойте бак грязной воды",
                     [("Моет и пылесосит за один проход", "Aqvion Pro", AQV, "rezhimy")]),
            price_cols=[AQV], cards=("rezhimy", [AQV])),
    7: dict(src="07_cena-kofemashiny-dlya-doma.html",
            slug="cena-kofemashiny-dlya-doma",
            anchors=["ot-chego", "tipy", "za-chto-platit", "rashody", "sravnenie", "faq"],
            summary=("Цену определяют тип машины, капучинатор и удобство. Для эспрессо хватит капсульной 4 в 1, для капучино каждый день стоит доплатить за автоматический капучинатор",
                     [("Капсулы, чалды и молотый", "CoffeeMaker Classic", COF, "sravnenie"), ("Автоматический капучинатор", "Caffio Professional", CAF, "sravnenie")]),
            price_cols=[COF, CAF], cards=("sravnenie", [COF, CAF])),
    8: dict(src="08_chto-podarit-zhene-na-novyj-god.html",
            slug="chto-podarit-zhene-na-novyj-god",
            anchors=["kak-vybrat", "kofe", "kuhnya", "uborka", "zdorove", "do-10000", "sertifikat", "faq"],
            summary=("Выбирайте технику под её привычки: кофе по утрам, готовка, уборка или домашние тренировки. Не уверены, что угадаете, подарите сертификат",
                     [("Капучино одной кнопкой", "Caffio Professional", CAF, "kofe"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "kuhnya"),
                      ("Полы без ведра и тряпки", "Aqvion Pro", AQV, "uborka"), ("Тренировки дома", "uFit 2D Standard", S2, "zdorove")]),  # 17.12: 3D снята с сайта
            price_cols=[CAF, DUAL, AQV, CLN, S2], cards={"kofe": [CAF], "kuhnya": [DUAL], "uborka": [AQV, CLN], "zdorove": [S2]}, theme=NY),
    9: dict(src="09_besprovodnoj-moyushhij-pylesos-plyusy-i-minusy.html",
            slug="besprovodnoj-moyushhij-pylesos-plyusy-i-minusy",
            anchors=["kak-rabotaet", "plyusy", "minusy", "komu", "sravnenie", "faq"],
            summary=("Моет и пылесосит за один проход и сам чистит щётку. Минусы: вес, время работы от аккумулятора и уход за баками после каждой уборки",
                     [("Беспроводной, моет полы", "Aqvion Pro", AQV, "sravnenie"), ("От сети, пар и мебель", "Cleneo Pro", CLN, "sravnenie")]),
            price_cols=[AQV, CLN], cards=("sravnenie", [AQV, CLN])),
    10: dict(src="10_cena-aerogrilya.html",
             slug="cena-aerogrilya",
             anchors=["ot-chego", "platit", "sekonomit", "sravnenie", "proverit", "faq"],
             summary=("Цену определяют объём, число чаш и мощность. Платите за объём под семью и за вторую чашу, если готовите ужин целиком",
                      [("Одна чаша, 5,5 л", "AirChef", AIR, "sravnenie"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "sravnenie")]),
             price_cols=[AIR, DUAL], cards=("sravnenie", [AIR, DUAL])),
    # 09.12: план №12, 13, 15, 17, 19 (отзывы №14 и 16 ждут выгрузки отзывов)
    11: dict(src="11_kofemashina-dlya-ofisa.html",
             slug="kofemashina-dlya-ofisa",
             anchors=["skolko", "tipy", "parametry", "format", "sravnenie", "professionalnaya", "faq"],
             summary=("Посчитайте чашки в день и смотрите на бак, капучинатор и автоотключение. На 5–15 человек удобнее рожковая с баком 1,5 л и автоматическим капучинатором",
                      [("Бак 1,5 л и капучинатор", "Caffio Professional", CAF, "sravnenie"), ("Капсулы, до 5 человек", "CoffeeMaker Classic", COF, "sravnenie")]),
             price_cols=[COF, CAF], cards=("sravnenie", [CAF, COF])),
    12: dict(src="12_paroochistitel-ili-parovaya-shvabra.html",
             slug="paroochistitel-ili-parovaya-shvabra",
             anchors=["raznica", "2v1", "paroochistitel", "shvabra", "sravnenie", "nelzya", "faq"],
             summary=("Для квартиры удобнее паровая швабра 2 в 1: моет пол, а без трубки работает как ручной пароочиститель. Отдельный прибор нужен для долгой чистки больших площадей",
                      [("Лёгкая, 1,83 кг", "EcoSteam Pro", ECO, "sravnenie"), ("Пар до 150 °C, 5 бар", "SC-100 Max", SC, "sravnenie")]),
             price_cols=[ECO, SC], cards=("sravnenie", [ECO, SC])),
    13: dict(src="13_vertikalnyj-pylesos-ili-obychnyj.html",
             slug="vertikalnyj-pylesos-ili-obychnyj",
             anchors=["raznica", "zamenit", "ostavit", "harakteristiki", "sravnenie", "perehod", "faq"],
             summary=("Вертикальный заменит обычный в квартире, которую можно убрать на одном заряде. Для большого дома и ковров с длинным ворсом проводной стоит оставить",
                      [("Сухая уборка, 35 000 Па", "Aerlyn", AER, "sravnenie"), ("Пылесосит и моет пол", "Aqvion Pro", AQV, "sravnenie")]),
             price_cols=[AER, AQV], cards=("sravnenie", [AER, AQV])),
    14: dict(src="14_parovaya-shvabra-sborka-i-nasadki.html",
             slug="parovaya-shvabra-sborka-i-nasadki",
             anchors=["komplekt", "ecosteam", "sc-100", "nasadki", "oshibki", "uhod", "faq"],
             summary=("Собирайте холодную швабру без воды, тряпку на насадку ставьте всегда. Для швов щётка для швов, для плиты металлическая, для одежды насадка для отпаривания",
                      [("22 насадки", "EcoSteam Pro", ECO, "nasadki"), ("23 насадки", "SC-100 Max", SC, "nasadki")]),
             price_cols=[ECO, SC], cards=("nasadki", [ECO, SC])),
    15: dict(src="15_programmy-aerogrilya.html",
             slug="programmy-aerogrilya",
             anchors=["kak-rabotaet", "spisok", "doverat", "ruchnoj", "dve-chashi", "sovety", "faq"],
             summary=("Программа задаёт температуру и время под обычную порцию, их можно поправить. Свой рецепт, большая порция и разогрев на AirChef лучше в ручном режиме",
                      [("12 программ", "AirChef", AIR, "spisok"), ("18 программ, две чаши", "AirChef Dual Pro", DUAL, "spisok")]),
             price_cols=[AIR, DUAL], cards=("spisok", [AIR, DUAL])),
    # 10.12: рейтинги по данным Ozon (ratings/ozon-data-2026-12-10_kategorii-1-2.md), широкие таблицы в плотном режиме.
    # Место по числу функций из 5, при равенстве по отзывам. В строке нашей модели ячейка ЦЕНА_САЙТА = цена сайта при сборке.
    16: dict(src="16_luchshie-kapsulnye-kofemashiny-rejting.html",
             slug="luchshie-kapsulnye-kofemashiny-rejting",
             anchors=["metodika", "tablica", "coffeemaker-classic", "vyvody", "na-chto-smotret", "kakuyu-vybrat", "faq"],
             summary=("CoffeeMaker Classic на первом месте: единственная в сравнении с пятью функциями из пяти и с наибольшим числом отзывов на Ozon, 4 195 при оценке 4,9",
                      [("5 функций из 5", "CoffeeMaker Classic", COF, "coffeemaker-classic")]),
             price_cols=[COF], cards=("coffeemaker-classic", [COF]), wide=True),
    17: dict(src="17_luchshie-rozhkovye-kofemashiny-rejting.html",
             slug="luchshie-rozhkovye-kofemashiny-rejting",
             anchors=["metodika", "tablica", "caffio-professional", "vyvody", "na-chto-smotret", "kakuyu-vybrat", "faq"],
             summary=("Caffio Professional на первом месте: единственная в сравнении, где есть автоматический капучинатор, молочник, капсулы, чалды ESE и подогрев чашек",
                      [("5 функций из 5", "Caffio Professional", CAF, "caffio-professional")]),
             price_cols=[CAF], cards=("caffio-professional", [CAF]), wide=True),
    # 14.12: подарочные статьи по семантическому ядру «идеи подарков» (гипотезы С1–С5, Лена), см. ../../gift-semantics-2026-12/README.md
    21: dict(src="21_chto-podarit-muzhu-na-novyj-god.html",
             slug="chto-podarit-muzhu-na-novyj-god",
             anchors=["kak-vybrat", "kofe", "mashina", "kuhnya", "sport", "do-10000", "sertifikat", "faq"],
             summary=("Выбирайте по его привычкам: кофе по утрам, машина, мясо на выходных или тренировки дома. Не уверены, что угадаете, подарите сертификат",
                      [("Капучино одной кнопкой", "Caffio Professional", CAF, "kofe"), ("Салон машины и диван", "Cleneo Pro", CLN, "mashina"),
                       ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "kuhnya"), ("Тренировки дома", "uFit 2D Standard", S2, "sport")]),
             price_cols=[CAF, CLN, DUAL, S2], cards={"kofe": [CAF], "mashina": [CLN], "kuhnya": [DUAL], "sport": [S2]}, theme=NY),
    22: dict(src="22_chto-podarit-roditelyam-na-novyj-god.html",
             slug="chto-podarit-roditelyam-na-novyj-god",
             anchors=["kak-vybrat", "mame", "pape", "okna", "babushke", "svekrovi", "obshchij", "faq"],
             summary=("Родителям дарите технику, которая снимает тяжёлую работу и проста в управлении: аэрогриль, кофемашину, лёгкий пылесос или робот для окон",
                      [("Ужин без сковороды", "AirChef", AIR, "mame"), ("Кофе нажатием кнопки", "CoffeeMaker Classic", COF, "pape"),
                       ("Окна без стремянки", "uClean Max", WIN, "okna"), ("Лёгкий, без шнура", "Aerlyn", AER, "babushke")]),
             price_cols=[AIR, COF, WIN, AER, ECO, DUAL, AQV],
             cards={"mame": [AIR], "pape": [COF], "okna": [WIN], "babushke": [AER, ECO], "obshchij": [DUAL, AQV]}, theme=NY),
    23: dict(src="23_aerogril-v-podarok.html",
             slug="aerogril-v-podarok",
             anchors=["horoshij-li", "komu", "plyusy-minusy", "kakoj", "k-podarku", "otkrytka", "faq"],
             summary=("Аэрогриль хороший подарок тому, кто готовит дома: для пары хватит AirChef на 5,5 литра, для семьи удобнее AirChef Dual Pro с двумя чашами",
                      [("2–4 человека, 12 программ", "AirChef", AIR, "kakoj"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "kakoj")]),
             price_cols=[AIR, DUAL], cards={"kakoj": [AIR, DUAL]}, theme=NY),
    24: dict(src="24_poleznye-podarki-dlya-doma.html",
             slug="poleznye-podarki-dlya-doma",
             anchors=["chto-znachit", "kuhnya", "uborka", "okna", "zabota", "byudzhet", "ne-oshibitsya", "faq"],
             summary=("Полезный подарок забирает ежедневную задачу: кофе, ужин, полы или окна. Выбирайте под привычки человека и проверьте, есть ли для техники место",
                      [("Капучино одной кнопкой", "Caffio Professional", CAF, "kuhnya"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "kuhnya"),
                       ("Моет и пылесосит сразу", "Aqvion Pro", AQV, "uborka"), ("Окна без стремянки", "uClean Max", WIN, "okna")]),
             price_cols=[CAF, DUAL, AQV, ECO, WIN, S2], cards={"kuhnya": [CAF, DUAL], "uborka": [AQV, ECO], "okna": [WIN], "zabota": [S2]}, theme=NY),
    25: dict(src="25_podarok-na-novosele.html",
             slug="podarok-na-novosele",
             anchors=["kak-vybrat", "kuhnya", "uborka", "dom", "vskladchinu", "faq"],
             summary=("Спросите хозяев, чего не хватает: после переезда чаще всего нужна техника для кухни и уборки. Вскладчину можно подарить одну хорошую вещь",
                      [("Капсулы, чалды и молотый", "CoffeeMaker Classic", COF, "kuhnya"), ("Моет и пылесосит сразу", "Aqvion Pro", AQV, "uborka"),
                       ("Окна без стремянки", "uClean Max", WIN, "dom"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "vskladchinu")]),
             price_cols=[COF, AIR, AQV, SC, AST, WIN, DUAL], cards={"kuhnya": [COF, AIR], "uborka": [AQV, SC], "dom": [AST, WIN], "vskladchinu": [DUAL]}),
    # 16.12: «подарок маме на Новый год» 16 865 и «что подарить маме на новый год» 11 811, пробел из семантики 14.12
    26: dict(src="26_chto-podarit-mame-na-novyj-god.html",
             slug="chto-podarit-mame-na-novyj-god",
             anchors=["kak-vybrat", "kofe", "gotovit", "poly", "okna", "dlya-sebya", "byudzhet", "faq"],
             summary=("Начните с её дня: кофе по утрам, готовка на всю семью, полы или окна. Технику для уборки дарите, только если мама сама о ней говорила",
                      [("Капсулы, чалды и молотый", "CoffeeMaker Classic", COF, "kofe"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "gotovit"),
                       ("Пол паром, 1,83 кг", "EcoSteam Pro", ECO, "poly"), ("Окна без стремянки", "uClean Max", WIN, "okna")]),
             price_cols=[AIR, ECO, WIN, COF, DUAL, AQV],
             cards={"kofe": [COF, CAF], "gotovit": [AIR, DUAL], "poly": [ECO, AQV], "okna": [WIN], "dlya-sebya": [S2]}, theme=NY),
    # 16.12: план 100 статей № 45, 38, 44 (рейтинги 27 и 28 ждут данных Ozon, в сборку не входят)
    29: dict(src="29_novogodnee-menyu-v-aerogrile.html",
             slug="novogodnee-menyu-v-aerogrile",
             anchors=["plan", "kurica", "rebryshki", "ryba", "krevetki", "kartofel", "ovoshchi", "keks", "faq"],
             summary=("Начните с горячего, гарнир готовьте, пока мясо отдыхает. В аэрогриле с двумя чашами горячее и гарнир будут готовы одновременно",
                      [("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "plan"), ("2–4 человека, 12 программ", "AirChef", AIR, "kurica")]),
             price_cols=[AIR, DUAL], cards={"plan": [DUAL], "kartofel": [AIR]}, theme=NY),
    30: dict(src="30_samoochistka-i-sushka-moyushhego-pylesosa.html",
             slug="samoochistka-i-sushka-moyushhego-pylesosa",
             anchors=["zachem", "kak-rabotaet", "sushka", "rukami", "komu", "aqvion", "faq"],
             summary=("База промывает и сушит валик, но бак грязной воды и фильтр всё равно моете вы. Самоочистка нужнее всего, если дома дети или животные",
                      [("Самоочистка и сушка 65 °C", "Aqvion Pro", AQV, "aqvion")]),
             price_cols=[AQV], cards={"aqvion": [AQV]}),
    31: dict(src="31_moshhnaya-parovaya-shvabra.html",
             slug="moshhnaya-parovaya-shvabra",
             anchors=["vatty", "davlenie", "gradusy", "podacha", "kakaya", "faq"],
             summary=("Мощность паровой швабры это не только ватты: для швов и плиты важны давление и температура пара, для пола подача пара",
                      [("150 °C и 5 бар", "SC-100 Max", SC, "kakaya"), ("Лёгкая, 1,83 кг", "EcoSteam Pro", ECO, "kakaya")]),
             price_cols=[ECO, SC], cards={"kakaya": [SC, ECO]}),
    # 17.12: план 100 статей № 37, 29, 23, 51, 57
    32: dict(src="32_podarok-kofemanu-na-novyj-god.html",
             slug="podarok-kofemanu-na-novyj-god",
             anchors=["chto-uznat", "espresso", "kapuchino", "zerna", "sravnenie", "k-podarku", "faq"],
             summary=("Выбирайте под его напиток: для эспрессо капсульную, для капучино рожковую с автоматическим капучинатором, для зёрен кофемашину с кофемолкой",
                      [("Эспрессо и американо", "CoffeeMaker Classic", COF, "espresso"), ("Капучино одной кнопкой", "Caffio Professional", CAF, "kapuchino"),
                       ("Зёрна, 20 степеней помола", "CremaX", "cremax", "zerna")]),
             price_cols=[COF, CAF, "cremax"], cards={"espresso": [COF], "kapuchino": [CAF], "zerna": ["cremax"]}, theme=NY),
    33: dict(src="33_robot-dlya-mojki-okon.html",
             slug="robot-dlya-mojki-okon",
             anchors=["derzhitsya", "moet", "bezopasnost", "chto-otmoet", "podgotovka", "komu", "faq"],
             summary=("Робот держится на стекле вакуумом, сам распыляет воду и проходит окно по маршруту. Снаружи его страхует трос, закреплённый в квартире",
                      [("Окна без стремянки", "uClean Max", WIN, "bezopasnost")]),
             price_cols=[WIN], cards={"komu": [WIN]}),
    34: dict(src="34_moshhnyj-vertikalnyj-pylesos.html",
             slug="moshhnyj-vertikalnyj-pylesos",
             anchors=["vatty", "paskali", "aervatty", "sravnivat", "kakaya", "aerlyn", "faq"],
             summary=("Ватты показывают потребление мотора, а силу уборки паскали и аэроватты. Сравнивайте одинаковые единицы в одном режиме и смотрите на щётку",
                      [("420 Вт, до 35 кПа", "Aerlyn", AER, "aerlyn")]),
             price_cols=[AER, AQV], cards={"aerlyn": [AER]}),
    35: dict(src="35_skolko-elektrichestva-tratit-aerogril.html",
             slug="skolko-elektrichestva-tratit-aerogril",
             anchors=["formula", "raschet", "nizhe", "mesyac", "duhovka", "ekonomnee", "faq"],
             summary=("Расход = мощность в кВт × время в часах. AirChef 1 500 Вт за 30 минут тратит не больше 0,75 кВт·ч, на практике меньше из-за термостата",
                      [("1 500 Вт, 5,5 л", "AirChef", AIR, "raschet"), ("Две чаши, 7 и 5 л", "AirChef Dual Pro", DUAL, "raschet")]),
             price_cols=[AIR, DUAL], cards={"raschet": [AIR, DUAL]}),
    36: dict(src="36_kak-pomyt-okna-zimoj.html",
             slug="kak-pomyt-okna-zimoj",
             anchors=["kogda", "chem", "poryadok", "robot", "poteyut", "novyj-god", "faq"],
             summary=("Изнутри мойте как обычно, снаружи только в оттепель или слабый мороз без ветра: минимум воды, средство на спиртовой основе и сразу насухо",
                      [("Окна без стремянки", "uClean Max", WIN, "robot")]),
             price_cols=[WIN], cards={"robot": [WIN]}, theme=NY),
    # 22.12: план 100 статей № 63, 30, 58, 60, 91 (факты с карточек сайта 22.12)
    37: dict(src="37_moyushhij-pylesos-s-parom.html",
             slug="moyushhij-pylesos-s-parom",
             anchors=["kak-rabotaet", "rezhimy", "chto-chistit", "nelzya", "divan", "cleneo", "faq"],
             summary=("Пар размягчает жирные и засохшие пятна, а пылесос сразу забирает их вместе с водой. Свежее вино и ягоды чистите холодной водой, пар для них не нужен",
                      [("Пар, 4 режима, 11 насадок", "Cleneo Pro", CLN, "cleneo")]),
             price_cols=[CLN], cards={"cleneo": [CLN]}),
    38: dict(src="38_vertikalnyj-pylesos-s-vlazhnoj-uborkoj.html",
             slug="vertikalnyj-pylesos-s-vlazhnoj-uborkoj",
             anchors=["kak-rabotaet", "salfetka", "valik", "sravnenie", "kakoj", "nashi", "faq"],
             summary=("Салфетка освежает пол после сухой уборки, валик моет его и собирает грязную воду. Для детей, питомцев и кухни выбирайте валик",
                      [("Салфетка, до 35 000 Па", "Aerlyn", AER, "salfetka"), ("Валик, самоочистка", "Aqvion Pro", AQV, "valik")]),
             price_cols=[AER, AQV], cards={"nashi": [AER, AQV]}),
    39: dict(src="39_antiprigarnoe-pokrytie-aerogrilya.html",
             slug="antiprigarnoe-pokrytie-aerogrilya",
             anchors=["kakoe", "pochemu", "nelzya", "kak-myt", "kak-gotovit", "povrezhdeno", "nashi", "faq"],
             summary=("Покрытие портят металлические приборы, абразивы и спреи для жарки. Мойте чашу тёплой водой и мягкой губкой, переворачивайте еду силиконом",
                      [("Тефлоновая чаша 5,5 л", "AirChef", AIR, "kakoe"), ("Две чаши, можно в ПММ", "AirChef Dual Pro", DUAL, "kak-myt")]),
             price_cols=[AIR, DUAL], cards={"nashi": [AIR, DUAL]}),
    40: dict(src="40_davlenie-v-kofemashine.html",
             slug="davlenie-v-kofemashine",
             anchors=["chto-takoe", "9-bar", "zachem", "ulka", "vazhnee", "sravnenie", "faq"],
             summary=("Эспрессо заваривают при 9 бар, а 19–20 бар в карточке это запас помпы, чтобы давление не проседало. На вкус сильнее влияют помол, температура и предсмачивание",
                      [("ULKA 19–20 бар, капучинатор", "Caffio Professional", CAF, "sravnenie"), ("ULKA 20 бар, кофемолка", "CremaX", "cremax", "sravnenie")]),
             price_cols=[CAF, "cremax"], cards={"sravnenie": [CAF, "cremax"]}),
    41: dict(src="41_kak-ubrat-pyatna-posle-prazdnika.html",
             slug="kak-ubrat-pyatna-posle-prazdnika",
             anchors=["pravila", "vino", "vosk", "zhir", "kovry", "pol", "nelzya", "faq"],
             summary=("Не трите пятно и начинайте с холодной воды: так уходит вино. Воск сначала замораживают, жир размягчают тёплой водой или паром",
                      [("Холодная вода и пар", "Cleneo Pro", CLN, "vino"), ("Пар 150 °C для плиты", "SC-100 Max", SC, "zhir"), ("Моет и собирает пролитое", "Aqvion Pro", AQV, "pol")]),
             price_cols=[CLN, SC, AQV], cards={"vino": [CLN], "zhir": [SC], "pol": [AQV]}, theme=NY),
    # 29.12: январские статьи без NEWYEAR20 (promo=False), новинки и сезон
    42: dict(src="42_kak-vybrat-pogruzhnoj-blender.html", slug="kak-vybrat-pogruzhnoj-blender", promo=False,
             anchors=["moshchnost", "skorosti", "nasadki", "4v1-ili-8v1", "uhod", "sravnenie", "faq"],
             summary=("Смотрите на плавную регулировку скорости, металлическую ножку и набор насадок. Если часто режете салаты, берите модель с чашей-комбайном",
                      [("Ножка, венчик, пюре, измельчитель", "MixChef 4 в 1", MIX, "nasadki"), ("Плюс чаша-комбайн 2 л", "MixChef Pro 8 в 1", MIXP, "4v1-ili-8v1")]),
             price_cols=[MIX, MIXP], cards={"sravnenie": [MIX, MIXP]}),
    43: dict(src="43_blender-ili-kuhonnyj-kombajn.html", slug="blender-ili-kuhonnyj-kombajn", promo=False,
             anchors=["raznica", "blender", "kombajn", "2-v-1", "kak-vybrat", "mixchef-pro", "faq"],
             summary=("Блендер для супов-пюре, смузи и соусов, комбайн для нарезки и тёрки. Погружной блендер с чашей-комбайном закрывает обе задачи и не занимает стол",
                      [("Блендер для супов и смузи", "MixChef 4 в 1", MIX, "blender"), ("Блендер и комбайн в одном", "MixChef Pro 8 в 1", MIXP, "2-v-1")]),
             price_cols=[MIX, MIXP], cards={"blender": [MIX], "mixchef-pro": [MIXP]}),
    44: dict(src="44_legkij-besprovodnoj-pylesos.html", slug="legkij-besprovodnoj-pylesos", promo=False,
             anchors=["ves", "vremya", "moshchnost", "nasadki", "filtr", "sravnenie", "faq"],
             summary=("Для ежедневной уборки берите пылесос около 2,5 кг, который становится ручным. Смотрите на площадь на одном заряде, турбо для ковров и моющийся фильтр",
                      [("2,4 кг, подсветка, HEPA", "VacFlow", VAC, "ves"), ("35 000 Па, авторежим", "Aerlyn", AER, "sravnenie")]),
             price_cols=[VAC, AER], cards={"sravnenie": [VAC, AER]}),
    45: dict(src="45_moyushhij-pylesos-dlya-doma-s-detmi-i-pitomcami.html", slug="moyushhij-pylesos-dlya-doma-s-detmi-i-pitomcami", promo=False,
             anchors=["zachem", "sherst", "kroshki", "kovry", "gigiena", "kakoj", "faq"],
             summary=("Нужен пылесос, который собирает мусор и моет за один проход, с раздельными баками и самоочисткой валика: так шерсть и грязная вода не копятся",
                      [("Самоочистка на станции", "Lunaris", LUN, "zachem"), ("Самоочистка и сушка", "Aqvion Pro", AQV, "kakoj")]),
             price_cols=[LUN, AQV], cards={"kakoj": [LUN, AQV]}),
    46: dict(src="46_uborka-posle-novogodnih-prazdnikov.html", slug="uborka-posle-novogodnih-prazdnikov", promo=False,
             anchors=["plan", "s-chego", "kuhnya", "poly", "tekstil", "posle", "faq"],
             summary=("Идите сверху вниз и от сухой уборки к влажной: сначала мусор и украшения, потом кухня, сухой пылесос для хвои и блёсток и в конце мытьё полов",
                      [("Хвоя и блёстки", "VacFlow", VAC, "poly"), ("Мыть без ведра", "Lunaris", LUN, "poly"), ("Пар для плиты", "SC-100 Max", SC, "kuhnya")]),
             price_cols=[VAC, LUN, SC], cards={"kuhnya": [SC], "poly": [VAC, LUN]}),
    # 29.12: поздравление с Новым годом (бренд), без NEWYEAR20, новогодняя тема
    47: dict(src="47_s-novym-godom-2027.html", slug="s-novym-godom-2027", promo=False, theme=NY,
             anchors=["spasibo", "novinki", "chitat", "prazdniki", "pozhelaniya"],
             summary=("Спасибо, что выбирали Luxhommè в 2026 году. За год в каталоге появились 11 новых моделей, а до 5 января действует скидка 20% на заказ от 2 товаров",
                      [("Новинка декабря", "Lunaris", LUN, "novinki"), ("Новинка декабря", "MixChef Pro 8 в 1", MIXP, "novinki"), ("Новинка октября", "CremaX", "cremax", "novinki")]),
             price_cols=[LUN, MIXP, "cremax"], cards={"novinki": [LUN, MIXP]}),
}

LINK = f"color:{INK};"
EXT = ("https://luxhomme.store",)


def style_links(h):
    """Ссылкам цвет текста; внешним (исследования) новая вкладка и nofollow не ставим, только noopener."""
    def f(m):
        href = m.group(1)
        ext = "" if href.startswith(EXT) else ' target="_blank" rel="noopener"'
        return f'<a href="{href}" style="{LINK}"{ext}>'
    return re.sub(r'<a href="([^"]+)">', f, h)


def nbsp(h):
    """Неразрывный пробел в числах вида 5 000 и 12 481 (только в тексте, не в атрибутах): число не рвётся на две строки."""
    return re.sub(r">([^<]+)<", lambda m: ">" + re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", m.group(1)) + "<", h)


def text(h):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def parse(src):
    s = open(os.path.join(SRC, src), encoding="utf-8").read()
    serv = dict((text(a), text(b)) for a, b in re.findall(r"<tr><td><b>(.*?)</b></td><td>(.*?)</td></tr>", s[:s.index("<h1>")]))
    body = s[s.index("</h1>") + 5:s.index("</body>")]
    title = text(re.search(r"<h1>(.*?)</h1>", s, re.S).group(1))
    els = [(m.group(1), m.group(2).strip()) for m in re.finditer(r"<(h2|h3|p|ul|ol|table)\b[^>]*>(.*?)</\1>", body, re.S)]
    return title, serv, els


def build(n, cat, promo=True):
    c = A[n]
    promo = promo and c.get("promo", True)
    title, serv, els = parse(c["src"])
    excerpt = serv["Отрывок (description)"]
    assert serv["URL"] == f"/blog/{c['slug']}", serv["URL"]
    price = lambda s: cat[s][0]
    for s in c["price_cols"]:
        assert s in cat, s

    h2s = [text(x) for t, x in els if t == "h2"]
    assert len(h2s) == len(c["anchors"]), (h2s, c["anchors"])
    anchor = dict(zip(h2s, c["anchors"]))

    d = Doc(c.get("theme"))
    lead, rest = els[0], els[1:]
    assert lead[0] == "p"
    d.para(style_links(lead[1]), "font-size:19px;line-height:1.6;margin-bottom:28px;")
    st, cards = c["summary"]
    d.summary("Если коротко", st, [(x, nm, rub(price(s)), a) for x, nm, s, a in cards if cat[s][1]])
    d.toc([(anchor[h], h) for h in h2s])

    promo_html = None
    sec, num, faq = None, 0, []
    dropped = []

    def close_section():
        if faq:
            d.faq(faq.copy())
            faq.clear()
        cmap = c["cards"] if isinstance(c["cards"], dict) else {c["cards"][0]: c["cards"][1]}
        for s in cmap.get(sec, []):
            if cat[s][1]:
                d.card(s, price(s), "Для тех, кто")

    i = 0
    while i < len(rest):
        t, x = rest[i]
        if t == "h2":
            close_section()
            h = text(x)
            sec = anchor[h]
            if sec == "faq" and promo:
                d.dark("До 31 декабря", "−20%", "на весь заказ на сайте",
                       "Введите промокод при оформлении заказа. Он действует до 31 декабря.",
                       "Выбрать технику →", f"{S}/catalog", code="NEWYEAR20")
            num += 1
            d.h2(f"{num:02d}", h, sec)
        elif sec == "faq" and t == "h3":
            q = text(x)
            assert rest[i + 1][0] == "p", q
            faq.append((q, style_links(rest[i + 1][1])))
            i += 1
        elif t == "h3":
            d.raw(f'<h3 style="font-size:21px;line-height:1.3;font-weight:600;margin:32px 0 10px;">{text(x)}</h3>')
        elif t == "p":
            if "NEWYEAR20" in x:
                promo_html = x
            else:
                d.para(style_links(x))
        elif t in ("ul", "ol"):
            items = re.findall(r"<li>(.*?)</li>", x, re.S)
            tag = t
            small = "font-size:15px;" if sec == "istochniki" else "font-size:17px;"
            d.raw(f'<{tag} style="list-style:{"disc" if tag == "ul" else "decimal"} outside;padding-left:1.25em;margin:0 0 22px;">' + "".join(
                f'<li style="display:list-item;{small}line-height:1.6;margin:0 0 8px;padding-left:4px;">{style_links(li.strip())}</li>' for li in items) + f"</{tag}>")
        elif t == "table":
            rows = [re.findall(r"<td>(.*?)</td>", r, re.S) for r in re.findall(r"<tr>(.*?)</tr>", x, re.S)]
            head = [text(v) for v in rows[0]]
            body = []
            for r in rows[1:]:
                first = text(r[0])
                if first.startswith("Цена"):
                    assert len(r) - 1 == len(c["price_cols"]), (first, c["price_cols"])
                    r = ["Цена"] + [rub(price(s)) for s in c["price_cols"]]
                if any(not text(v) for v in r):
                    dropped.append(first)
                    continue
                ours = ""
                if c.get("wide"):
                    r = [v.replace("ЦЕНА_САЙТА", rub(price(c["price_cols"][0]))).replace(" ₽", "\u00a0₽") for v in r]  # «₽» не уходит на новую строку
                    ours = "background:#F4F2EA;" if "luxhomme.store/products/" in "".join(r) else ""  # строка нашей модели
                short = lambda v: "white-space:nowrap;" if c.get("wide") and len(text(v)) <= 8 else ""  # «0,6 л», «н/д» не рвутся
                body.append([(style_links(v.strip()), ("font-weight:700;" if j == 0 else "") + ours + short(v)) for j, v in enumerate(r)])
            if c.get("wide") and len(head) > 6:
                d.table(head, body, min_width=820, dense=True)
            else:
                d.table(head, body, min_width=520 if len(head) > 2 else 0)
        i += 1
    close_section()
    assert promo_html is not None or not promo, "нет строки с промокодом"

    content = nbsp(d.html())
    check(title, excerpt, content)
    low = content.lower()
    assert "премиал" not in low and "премиум" not in low and "LUXHOMM" not in content
    assert "Цена на 07.12" not in content and "ЦЕНА_САЙТА" not in content
    covers = json.load(open(os.path.join(HERE, "covers.json"))) if os.path.exists(os.path.join(HERE, "covers.json")) else {}
    post = {"title": title, "slug": c["slug"], "content": content, "excerpt": excerpt, "featured_media": covers.get(str(n), {}).get("id", 0)}
    json.dump(post, open(os.path.join(HERE, f"post_{n:02d}.json"), "w"), ensure_ascii=False)
    print(f"{n:02d} {title} | {len(content)} символов | description {len(excerpt)} | цены:",
          {s: cat[s] for s in c["price_cols"]}, "| без строк:", dropped or "-")
    return post


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    ns = list(A) if which == "all" else [int(which)]
    cat = catalog()
    for n in ns:
        p = build(n, cat)
        if "--draft" in sys.argv:
            r = save_draft(os.path.join(HERE, f"draft_{n:02d}.json"), p["title"], p["slug"], p["content"], p["excerpt"], p["featured_media"])
            print("   черновик:", r["id"], r["status"], f"https://luxhomme.store/wp-admin/post.php?post={r['id']}&action=edit")
