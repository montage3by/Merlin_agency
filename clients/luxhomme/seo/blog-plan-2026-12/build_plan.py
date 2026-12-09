"""План SEO-статей блога luxhomme.store на декабрь 2026: 100 статей, 07.12 = 5, 08–30.12 по 4, 31.12 = 3.
Частоты только из выгрузок: А = лист «Число запросов» таблицы агентства «План развития сайта»
(Wordstat, базовая и точная «!»), И = research/semantika-vertikalnyj-moyushhij-pylesos.csv (Wordstat, базовая).
usage: python3 -I build_plan.py <out_dir>"""
import datetime as dt
import os
import sys

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

OUT = sys.argv[1]
D = lambda d: dt.date(2026, 12, d)

# ВЧ-кластеры: запрос, базовая, точная (А)
K = {
    "aero": "аэрогриль: 4 516 006 / 71 829",
    "cof": "кофемашина: 1 932 042 / 24 953",
    "caps": "капсульная кофемашина: 76 736 / 6 538",
    "vac": "вертикальный пылесос: 481 626 / 7 573",
    "wvac": "вертикальный моющий пылесос: 142 553 / 7 128",
    "cordless": "беспроводной вертикальный пылесос: 127 570 / 7 338",
    "wash": "моющий пылесос для дома: 58 922 / 7 020",
    "steam": "паровая швабра: 71 709 / 3 986",
    "vib": "виброплатформа: 94 430 / 5 685",
    "win": "нет в выгрузке",
}

ROWS = []


def R(cat, h1, typ, main, base, exact, src, k, extra, products, links, comment="",
      fixed=None, earliest=None, latest=None, status="Не начата"):
    ROWS.append(dict(cat=cat, h1=h1, typ=typ, main=main, base=base, exact=exact, src=src, k=K.get(k, k),
                     extra=extra, products=products, links=links, comment=comment, fixed=fixed,
                     earliest=earliest, latest=latest, status=status))


# ---------- 07.12: пять статей сегодня ----------
R("Паровая швабра", "Паровая швабра: польза и вред, кому она подходит", "Гид",
  "паровая швабра", 71709, 3986, "А", "steam",
  "паровая швабра отзывы 4 094 / 264; паровая швабра для дома 5 285 / 85; для дезинфекции 9; для аллергиков 3",
  "EcoSteam Pro, SC-100 Max",
  "kak-vybrat-parovuyu-shvabru-dlya-kvartiry-i-chastnogo-doma; parovaya-shvabra-chto-mozhno-chistit; luchshie-parovye-shvabry-dlya-doma-rejting-modelej-luxhomm",
  "Выбор и поверхности уже есть в блоге, здесь польза, ограничения и кому не подходит. Про бактерии только со ссылкой на источник.",
  fixed=D(7), status="Опубликована 07.12")
R("Кофемашина", "Кофемашина для капсул Nespresso, Dolce Gusto и чалд", "Как выбрать",
  "кофемашина для капсул nespresso", 3341, 23, "А", "caps",
  "кофемашина для чалд 1 635 / 2; кофемашина для капсул dolce gusto 1 486 / 3; для капсул и молотого кофе 558 / 36; универсальная капсульная 239 / 21; для nespresso и dolce gusto 183 / 1",
  "CoffeeMaker Classic, Caffio Professional",
  "kofemashina-4-v-1; kapsulnaya-kofemashina-dlya-doma; novye-kofemashiny-luxhomme",
  "В kofemashina-4-v-1 про одну машину, здесь выбор по формату капсул: совместимость, цена чашки, какую машину брать. Ссылка на новинки (novye-kofemashiny-luxhomme, задача Битрикс 39369).",
  fixed=D(7), status="Опубликована 07.12")
R("Пылесос", "Беспроводной вертикальный пылесос: как выбрать по батарее", "Как выбрать",
  "беспроводной вертикальный пылесос", 127570, 7338, "А", "vac",
  "аккумуляторный вертикальный пылесос 4 210 / 171; моющий пылесос до 60 минут 252; вертикальный пылесос до 60 минут работы 78",
  "Aerlyn, Aqvion Pro",
  "kakoy-vertikalnyy-pylesos-vybrat; kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry; luchshie-vertikalnye-pylesosy-dlya-doma-kak-vybrat-podhodyashhuyu-model",
  "Ёмкость и время работы только из карточек (Aerlyn 2200 мА·ч), без округлений.",
  fixed=D(7), status="Опубликована 07.12")
R("Аэрогриль", "Что такое аэрогриль и как он работает: плюсы и минусы", "Гид",
  "что такое аэрогриль; как работает аэрогриль", None, None, "—", "aero",
  "аэрогриль для дома 63 649 / 123 (в блоге есть kak-vybrat-aerogril-dlya-doma, ссылкой)",
  "AirChef, AirChef Dual Pro",
  "kak-vybrat-aerogril-dlya-doma; aerogril-ili-duhovka-chto-luchshe-vybrat-dlya-doma; aerogril-bez-masla",
  "Вход в самый большой кластер сайта. Выбор не повторять, ссылкой на kak-vybrat-aerogril-dlya-doma.",
  fixed=D(7), status="Опубликована 07.12")
R("Виброплатформа", "Виброплатформа uFit: как включить, режимы и музыка", "Инструкция",
  "виброплатформа luxhomme", 149, 9, "А", "vib",
  "виброплатформа с пультом 53 / 1 (позиция 31); с bluetooth 42 / 1; с музыкой 32 / 1 (позиция 67); 180 скоростей 29; 5 программ 14 (позиция 67)",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом",
  "pervye-trenirovki-na-vibroplatforme-doma; trenirovka-na-vibroplatforme-15-minut",
  "Перенос с 03.12, 07.12 уступила место ВЧ-теме. Черновик готов, запросы Алисы вели на PDF-инструкцию. Раздел о Bluetooth дописать по Word-инструкции клиента.",
  fixed=D(8), status="Опубликована 08.12")

# ---------- старый план, даты сохранены ----------
R("Подарки", "Что подарить жене на Новый год: полезная техника", "Подарки",
  "что подарить жене на новый год", None, None, "—", "сезонный спрос, нет в выгрузке",
  "подарок жене на новый год; подарок девушке на новый год",
  "Caffio Professional, Cleneo Pro, 3D с EMS и нагревом, AirChef Dual Pro",
  "chto-podarit-na-novyj-god-tehnika-dlya-doma; podarok-mame-po-byudzhetu",
  "Из плана ноября. CremaX на 07.12 нет в наличии: в подборку не ставить.", fixed=D(8), status="Опубликована 08.12")
R("Паровая швабра", "Паровая швабра EcoSteam Pro и SC-100 Max: сборка и насадки", "Инструкция",
  "паровая швабра с насадками", 2091, 153, "А", "steam",
  "luxhomme ecosteam pro насадки 62; luxhomme sc 100 max насадки 43; многофункциональная паровая швабра 163 / 12; паровая швабра 3 в 1 125 / 6",
  "EcoSteam Pro, SC-100 Max",
  "uhod-za-parovoy-shvabroy; parovaya-shvabra-chto-mozhno-chistit",
  "Из плана ноября. «Паровая швабра с насадками» на 13-й позиции. AirStream Pro на 07.12 нет в наличии.".replace("AirStream", "AirSteam"),
  fixed=D(10), status="Черновик 09.12, WP 5683886")
R("Подарки", "Подарок кофеману на Новый год: какую кофемашину выбрать", "Подарки",
  "кофемашина в подарок", 284, 2, "А", "cof",
  "подарок кофеману; какую кофемашину подарить",
  "CoffeeMaker Classic, Caffio Professional",
  "kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma; kakuyu-kofemashinu-vybrat-dlya-kapuchino-i-latte-doma",
  "Из плана ноября. CremaX нет в наличии.", fixed=D(15))
R("Аэрогриль", "Новогоднее меню в аэрогриле: 7 блюд к праздничному столу", "Рецепты",
  "новогоднее меню в аэрогриле", None, None, "—", "aero",
  "что приготовить в аэрогриле на новый год; горячее в аэрогриле",
  "AirChef Dual Pro, AirChef",
  "chto-prigotovit-v-aerogrile; aerogril-odna-ili-dve-chashi",
  "Из плана ноября. Режимы и время из инструкции AirChef.", fixed=D(17))
R("Сезон", "Уборка перед Новым годом за один день: кухня, ванная, полы", "Сезон",
  "уборка перед новым годом", None, None, "—", "steam",
  "генеральная уборка перед новым годом; уборка паром; паровая швабра для генеральной уборки 4 / 1",
  "EcoSteam Pro, SC-100 Max, Cleneo Pro",
  "plan-generalnoy-uborki-kvartiry; uborka-kuhni-parom; ochistka-mezhplitochnyh-shvov-parom",
  "Из плана ноября. Не дублирует план генеральной уборки, ссылается на него.", fixed=D(22))
R("Подарки", "Подарки до 10 000 ₽ в последний момент перед Новым годом", "Подарки",
  "подарок на новый год до 10000", None, None, "—", "сезонный спрос, нет в выгрузке",
  "что подарить родителям на новый год; подарок коллеге",
  "SC-100 Max, CoffeeMaker Classic, uFit 2D Pro, EcoSteam Pro, AirChef",
  "chto-podarit-na-novyj-god-tehnika-dlya-doma",
  "Из плана ноября. Последний день заказа с доставкой к 31.12 спросить у клиента.", fixed=D(24))
R("Сезон", "Как убрать после праздника: пятна от вина, воска и жира", "Сезон",
  "как вывести пятно от вина с дивана", None, None, "—", "wash",
  "как убрать воск с ковра; чем почистить диван дома",
  "Cleneo Pro, EcoSteam Pro, SC-100 Max",
  "moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat; parovaya-shvabra-chto-mozhno-chistit",
  "Из плана ноября.", fixed=D(29))
R("Виброплатформа", "Новогодние каникулы: 10 дней тренировок на виброплатформе", "Сезон",
  "тренировки дома на каникулах", None, None, "—", "vib",
  "как не набрать вес в новогодние праздники; виброплатформа для похудения 19 400 / 1 901",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом",
  "pervye-trenirovki-na-vibroplatforme-doma; trenirovka-na-vibroplatforme-15-minut",
  "Из плана ноября. Отложенная публикация в WordPress.", fixed=D(31))

# ---------- аэрогриль ----------
R("Аэрогриль", "Лучшие аэрогрили для дома: рейтинг по объёму и мощности", "Рейтинг",
  "лучший аэрогриль", 107457, 901, "А", "aero",
  "аэрогриль рейтинг 22 375 / 899",
  "AirChef, AirChef Dual Pro",
  "kak-vybrat-aerogril-dlya-doma; aerogril-odna-ili-dve-chashi",
  "Модели конкурентов от Ксюши или Насти. Характеристики из открытых источников с датой, без «мы лучше».",
  earliest=D(11))
R("Аэрогриль", "Аэрогриль: отзывы владельцев, за что хвалят и ругают", "Отзывы",
  "аэрогриль отзывы", 74728, 1353, "А", "aero", "",
  "AirChef, AirChef Dual Pro",
  "kak-vybrat-aerogril-dlya-doma; aerogril-ili-multivarka",
  "Только реальные отзывы с сайта и Ozon, выгрузку запросить у клиента.", earliest=D(10))
R("Аэрогриль", "Цена аэрогриля: сколько стоит хороший и за что вы платите", "Гид",
  "аэрогриль цена", 21252, 1251, "А", "aero", "аэрогриль до 5000 рублей 117 / 5",
  "AirChef, AirChef Dual Pro",
  "kak-vybrat-aerogril-dlya-doma",
  "Цены сайта на день публикации, рыночные диапазоны из открытых источников с датой.", status="Опубликована 08.12")
R("Аэрогриль", "Программы аэрогриля: что значит каждая и когда нужна ручная", "Гид",
  "аэрогриль с программами", 7012, 2, "А", "aero",
  "аэрогриль 12 программ 4 409 / 16 (позиция 9)",
  "AirChef (12 программ), AirChef Dual Pro (18 программ)",
  "kak-vybrat-aerogril-dlya-doma; chto-prigotovit-v-aerogrile",
  "«Аэрогриль 12 программ» на 9-й позиции: ссылка на карточку AirChef.", status="Черновик 09.12, WP 5683887")
R("Аэрогриль", "Недорогой аэрогриль: на чём можно экономить, а на чём нет", "Как выбрать",
  "аэрогриль недорого", 5610, 4, "А", "aero", "аэрогриль до 5000 рублей 117 / 5",
  "AirChef", "kak-vybrat-aerogril-dlya-doma; kakoy-obem-aerogrilya-vybrat", "")
R("Аэрогриль", "Выпечка в аэрогриле: что получается и как не пересушить", "Рецепты",
  "аэрогриль для выпечки", 4917, 75, "А", "aero", "",
  "AirChef, AirChef Dual Pro", "kak-razogrevat-edu-v-aerogrile; aerogril-ili-duhovka", "")
R("Аэрогриль", "Овощи в аэрогриле: таблица времени и температуры", "Рецепты",
  "аэрогриль для овощей", 4668, 1, "А", "aero", "",
  "AirChef", "chto-prigotovit-v-aerogrile; aerogril-bez-masla", "")
R("Аэрогриль", "Мясо в аэрогриле: время, температура и сочность", "Рецепты",
  "аэрогриль для мяса", 3351, 29, "А", "aero", "",
  "AirChef, AirChef Dual Pro", "chto-mozhno-gotovit-v-aerogrile-kazhdyj-den-idei-dlya-zavtraka-obeda-i-uzhina", "")
R("Аэрогриль", "Сколько электричества тратит аэрогриль: расчёт в рублях", "Вопрос-ответ",
  "аэрогриль 1500 вт", 2828, 9, "А", "aero", "",
  "AirChef, AirChef Dual Pro (3200 Вт)", "aerogril-ili-duhovka; kak-vybrat-aerogril-dlya-doma",
  "Мощность AirChef взять из карточки, тариф указать с датой.")
R("Аэрогриль", "Компактный аэрогриль: какой подойдёт для маленькой кухни", "Как выбрать",
  "компактный аэрогриль", 2673, 112, "А", "aero", "",
  "AirChef", "kakoy-obem-aerogrilya-vybrat; kofemashina-dlya-malenkoy-kuhni", "")
R("Аэрогриль", "Сенсор, окно, подсветка: какие функции аэрогриля нужны", "Как выбрать",
  "аэрогриль с сенсорным управлением", 2511, 41, "А", "aero",
  "аэрогриль с окном 1 557 / 4; с подсветкой 1 374 / 5; с книгой рецептов 1 148 / 8",
  "AirChef (окно и подсветка)", "kak-vybrat-aerogril-dlya-doma", "")
R("Аэрогриль", "Антипригарное покрытие аэрогриля: как не испортить чашу", "Гид",
  "аэрогриль с антипригарным покрытием", 2467, 541, "А", "aero", "",
  "AirChef, AirChef Dual Pro", "kak-uhazhivat-za-aerogrilem",
  "Уход уже есть в блоге: здесь типы покрытий и безопасность, уход ссылкой.")
R("Аэрогриль", "Рыба в аэрогриле: как запечь сочно и без запаха", "Рецепты",
  "аэрогриль для рыбы", 2351, 24, "А", "aero", "",
  "AirChef Dual Pro (запахи не смешиваются), AirChef", "chto-prigotovit-v-aerogrile", "")
R("Аэрогриль", "Аэрогриль в подарок: кому подойдёт и какой выбрать", "Подарки",
  "аэрогриль в подарок", 360, 2, "А", "aero", "",
  "AirChef, AirChef Dual Pro", "chto-podarit-na-novyj-god-tehnika-dlya-doma; aerogril-odna-ili-dve-chashi",
  "", latest=D(18))
R("Аэрогриль", "ПП-меню в аэрогриле на неделю: 21 блюдо почти без масла", "Рецепты",
  "аэрогриль для здорового питания", 103, 11, "А", "aero",
  "аэрогриль без масла 7 311 / 16 (есть статья aerogril-bez-masla, ссылкой)",
  "AirChef, AirChef Dual Pro", "aerogril-bez-masla; chto-prigotovit-v-aerogrile",
  "Под январский спрос на правильное питание.", earliest=D(27))
R("Аэрогриль", "Сушка в аэрогриле: фруктовые чипсы и пастила", "Рецепты",
  "аэрогриль для сушки фруктов", 59, 1, "А", "aero", "",
  "AirChef, AirChef Dual Pro", "chto-prigotovit-v-aerogrile", "")
R("Аэрогриль", "Аэрогриль и аэрофритюрница: есть ли разница", "Сравнение",
  "аэрофритюрница", None, None, "—", "aero", "",
  "AirChef, AirChef Dual Pro", "kak-vybrat-aerogril-dlya-doma; aerogril-ili-multivarka",
  "Частоты нет в выгрузке, перед написанием проверить в Wordstat.")
R("Аэрогриль", "Аэрогриль или микроволновка: что выбрать для разогрева", "Сравнение",
  "аэрогриль или микроволновка", None, None, "—", "aero", "",
  "AirChef", "kak-razogrevat-edu-v-aerogrile; aerogril-ili-duhovka",
  "Частоты нет в выгрузке, проверить в Wordstat.")
R("Аэрогриль", "Фольга, пергамент, стекло: что можно класть в аэрогриль", "Вопрос-ответ",
  "можно ли фольгу в аэрогриль", None, None, "—", "aero", "",
  "AirChef, AirChef Dual Pro", "kak-uhazhivat-za-aerogrilem",
  "Частоты нет в выгрузке. Ответы сверить с инструкцией AirChef.")
R("Аэрогриль", "Курица в аэрогриле: целиком, крылья, бёдра и грудка", "Рецепты",
  "курица в аэрогриле", None, None, "—", "aero", "",
  "AirChef Dual Pro (чаша 7 л), AirChef", "chto-prigotovit-v-aerogrile; aerogril-bez-masla",
  "Частоты нет в выгрузке, проверить в Wordstat.")
R("Аэрогриль", "Картофель в аэрогриле: фри, по-деревенски и запечённый", "Рецепты",
  "картофель в аэрогриле", None, None, "—", "aero", "",
  "AirChef, AirChef Dual Pro", "aerogril-bez-masla; chto-prigotovit-v-aerogrile",
  "Частоты нет в выгрузке, проверить в Wordstat.")

# ---------- кофемашины ----------
R("Кофемашина", "Цена кофемашины для дома: сколько стоит хорошая", "Гид",
  "кофемашина цена", 17250, 342, "А", "cof", "",
  "CoffeeMaker Classic, Caffio Professional",
  "kakuyu-kofemashinu-vybrat-dlya-doma-sovety-i-rekomendatsii; kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma",
  "Цены сайта на день публикации.", status="Опубликована 08.12")
R("Кофемашина", "Кофемашина для офиса: какую выбрать на 5–15 человек", "Как выбрать",
  "кофемашина для офиса", 3318, 639, "А", "cof", "",
  "Caffio Professional, CoffeeMaker Classic", "kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma",
  "Точная частота 639: спрос живой, конкуренция с B2B-продавцами.", status="Черновик 09.12, WP 5683883")
R("Кофемашина", "Недорогая кофемашина для дома до 10 000 ₽: что выбрать", "Как выбрать",
  "недорогая кофемашина для дома", 3030, 42, "А", "cof", "кофемашина до 10000 рублей 129 / 9",
  "CoffeeMaker Classic", "kapsulnaya-kofemashina-dlya-doma; kofemashina-4-v-1",
  "Цену CoffeeMaker Classic проверить в день публикации (07.12: 8 592 ₽).")
R("Кофемашина", "Лучшие капсульные кофемашины для дома: рейтинг", "Рейтинг",
  "лучшая капсульная кофемашина", 2574, 62, "А", "caps",
  "капсульная кофемашина рейтинг 928 / 99",
  "CoffeeMaker Classic, Caffio Professional", "kapsulnaya-kofemashina-dlya-doma; kofemashina-4-v-1",
  "Модели конкурентов от Ксюши или Насти, характеристики из открытых источников с датой.",
  earliest=D(11))
R("Кофемашина", "Капсульная кофемашина: отзывы, плюсы и минусы", "Отзывы",
  "капсульная кофемашина отзывы", 1653, 65, "А", "caps", "",
  "CoffeeMaker Classic", "kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma",
  "Только реальные отзывы с сайта и Ozon.", earliest=D(10))
R("Кофемашина", "Сколько электричества тратит кофемашина за месяц", "Вопрос-ответ",
  "кофемашина 1450 вт", 1454, 0, "А", "cof", "кофемашина с быстрым нагревом 9",
  "CoffeeMaker Classic, Caffio Professional (нагрев от 10 секунд)", "uhod-za-kapsulnoy-kofemashinoy",
  "Тариф указать с датой.")
R("Кофемашина", "Давление в кофемашине: зачем помпа на 19 и 20 бар", "Гид",
  "кофемашина с помпой", 786, 4, "А", "cof", "",
  "CoffeeMaker Classic (19 бар), Caffio Professional (помпа ULKA)", "espresso-lungo-americano-otlichiya",
  "")
R("Кофемашина", "Тихая кофемашина: от чего зависит шум и как выбрать", "Как выбрать",
  "тихая кофемашина", 746, 14, "А", "cof", "",
  "CoffeeMaker Classic, Caffio Professional", "kofemashina-dlya-malenkoy-kuhni",
  "Уровень шума писать только из характеристик производителя.")
R("Кофемашина", "Сколько стоит чашка кофе из капсулы, зёрен и кофейни", "Вопрос-ответ",
  "сколько стоит чашка кофе из капсулы", None, None, "—", "caps", "",
  "CoffeeMaker Classic, Caffio Professional", "kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma",
  "Цены капсул и кофе из открытых источников с датой.")
R("Кофемашина", "Рожковая кофемашина: как работает и кому подходит", "Гид",
  "рожковая кофемашина", None, None, "—", "cof", "",
  "Caffio Professional", "espresso-lungo-americano-otlichiya; kak-prigotovit-kapuchino-doma",
  "Частоты нет в выгрузке, проверить в Wordstat.")
R("Кофемашина", "Новогодние кофейные напитки: 7 рецептов на капсулах", "Рецепты",
  "кофе на новый год рецепты", None, None, "—", "cof", "",
  "CoffeeMaker Classic, Caffio Professional", "kak-prigotovit-kapuchino-doma",
  "Сезонная тема, частоты нет в выгрузке.", earliest=D(19), latest=D(30))

# ---------- пылесосы ----------
R("Пылесос", "Как мыть полы моющим пылесосом: порядок и 7 ошибок", "Инструкция",
  "моющий пылесос для дома", 58922, 7020, "А", "wash",
  "как мыть полы вертикальным пылесосом 293 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat; pylesos-dlya-laminata-i-plitki", "", status="Опубликована 08.12")
R("Пылесос", "Беспроводной моющий пылесос: плюсы и минусы для квартиры", "Гид",
  "беспроводной моющий пылесос", 49460, 907, "А", "wash",
  "аккумуляторный моющий пылесос 1 662 / 153",
  "Aqvion Pro", "vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat", "", status="Опубликована 08.12")
R("Пылесос", "Вертикальный пылесос или обычный: заменит ли он старый", "Сравнение",
  "вертикальный пылесос для дома", 38055, 369, "А", "vac", "",
  "Aerlyn, Aqvion Pro", "luchshie-vertikalnye-pylesosy-dlya-doma-kak-vybrat-podhodyashhuyu-model; kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry",
  "Не повторять «Лучшие вертикальные пылесосы для дома».", status="Черновик 09.12, WP 5683885")
R("Пылесос", "Вертикальный пылесос: за что его хвалят и ругают владельцы", "Отзывы",
  "вертикальный пылесос отзывы", 23295, 99, "А", "vac", "",
  "Aerlyn, Aqvion Pro", "kakoy-vertikalnyy-pylesos-vybrat",
  "Только реальные отзывы с сайта и Ozon.", earliest=D(10))
R("Пылесос", "Мощный вертикальный пылесос: что значат Вт, Па и АВт", "Гид",
  "мощный вертикальный пылесос", 19752, 520, "А", "vac",
  "мощный вертикальный моющий пылесос 4 872 (И); вертикальный пылесос 35 кпа 58",
  "Aerlyn (420 Вт), Aqvion Pro", "kakoy-vertikalnyy-pylesos-vybrat", "")
R("Пылесос", "Лучшие вертикальные моющие пылесосы: рейтинг для дома", "Рейтинг",
  "лучший вертикальный моющий пылесос", 12854, 459, "А", "wvac",
  "вертикальный моющий пылесос рейтинг 8 522 / 799 (А); рейтинг вертикальных моющих пылесосов 12 716; топ 4 892; рейтинг беспроводных 3 964 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat; vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat",
  "Модели конкурентов от Ксюши или Насти, характеристики из открытых источников с датой.", earliest=D(11))
R("Пылесос", "Вертикальный пылесос с влажной уборкой: салфетка или валик", "Как выбрать",
  "вертикальный пылесос с влажной уборкой", 9952, 683, "А", "vac",
  "пылесос для влажной уборки вертикальный моющий 5 268 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat", "")
R("Пылесос", "Может ли моющий пылесос убирать сухой мусор", "Вопрос-ответ",
  "вертикальный моющий пылесос сухая", 9907, None, "И", "wvac",
  "вертикальный пылесос моющий сухая и влажная 7 805; моющий и сухой уборки 7 152 (И); моющий пылесос для сухой и влажной уборки 7 765 / 140; вертикальный для сухой и влажной уборки 7 033 / 227 (А)",
  "Aqvion Pro, Aerlyn", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat", "")
R("Пылесос", "Самоочистка и сушка в моющем пылесосе: нужны ли они", "Гид",
  "вертикальный моющий пылесос с самоочисткой", 9098, None, "И", "wvac",
  "с сушкой 2 192; с самоочисткой и сушкой 1 595; рейтинг с самоочисткой 1 270 (И); с функцией самоочистки 1 398 / 54 (А)",
  "Aqvion Pro (самоочистка)", "vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat", "")
R("Пылесос", "Как моет вертикальный моющий пылесос и кому он подходит", "Гид",
  "вертикальный моющий пылесос как моет", 8587, None, "И", "wvac",
  "как работает вертикальный моющий пылесос 395 (И); вертикальный моющий пылесос 142 553 / 7 128 (А)",
  "Aqvion Pro (электролизная вода, два бака)", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat", "")
R("Пылесос", "Вертикальный моющий пылесос: отзывы, плюсы и минусы", "Отзывы",
  "вертикальный моющий пылесос отзывы", 8139, 220, "А", "wvac",
  "вертикальный моющий пылесос отзывы 12 496 (И); хороший моющий вертикальный пылесос отзывы 589 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat",
  "Только реальные отзывы с сайта и Ozon.", earliest=D(10))
R("Пылесос", "Моющий пылесос для ковров: можно ли и как правильно", "Инструкция",
  "вертикальный пылесос для ковров", 3899, 140, "А", "vac",
  "вертикальный моющий пылесос для ковров 1 120 (И)",
  "Aqvion Pro, Cleneo Pro", "pylesos-dlya-laminata-i-plitki; moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat", "")
R("Пылесос", "Вертикальный пылесос 2 в 1: ручной блок для мебели и машины", "Гид",
  "вертикальный пылесос 2 в 1", 2864, 26, "А", "vac",
  "вертикальный пылесос для мебели 1 065 / 11; для автомобиля 215 / 3",
  "Aerlyn", "kakoy-vertikalnyy-pylesos-vybrat",
  "Есть ли у Aerlyn ручной режим, проверить по карточке (в выгрузке есть «aerlyn вертикальный пылесос 2 в 1»).")
R("Пылесос", "Подсветка на щётке пылесоса: что она реально находит", "Гид",
  "вертикальный пылесос с подсветкой", 2483, 56, "А", "vac",
  "вертикальный моющий пылесос с подсветкой 548 (И)",
  "Aqvion Pro (насадка с подсветкой)", "kakoy-vertikalnyy-pylesos-vybrat", "")
R("Пылесос", "Станция для моющего пылесоса: что делает и стоит ли брать", "Гид",
  "моющий пылесос вертикальный станция", 2117, None, "И", "wvac",
  "моющий пылесос вертикальный со станцией 1 104; со станцией самоочистки 800 (И)",
  "Aqvion Pro", "vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat",
  "Есть ли станция у Aqvion Pro, уточнить. Если нет, статья информационная, без продажи.")
R("Пылесос", "Моющий пылесос с паром: как работает и что им чистить", "Гид",
  "паровые вертикальные моющие пылесосы", 1714, None, "И", "wvac",
  "вертикальный моющий пылесос с паром 1 574; лучшие паровые вертикальные моющие 690 (И)",
  "Cleneo Pro (режим пара)", "parovaya-shvabra-ili-moyushhij-pylesos-chto-luchshe-vybrat-dlya-doma; moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat",
  "Не сравнивать со шваброй: это уже есть в блоге.")
R("Пылесос", "Турбощётка в пылесосе: как работает и как снять волосы", "Инструкция",
  "вертикальный пылесос с турбощеткой", 1235, 60, "А", "vac", "",
  "Aerlyn (турбощётка)", "vertikalnyy-pylesos-dlya-doma-s-zhivotnymi; kakoj-pylesos-luchshe-vybrat-dlya-doma-s-zhivotnymi", "")
R("Пылесос", "Недорогой моющий пылесос: на чём экономят производители", "Как выбрать",
  "недорогие вертикальные моющие пылесосы", 1215, None, "И", "wvac",
  "бюджетный вертикальный моющий пылесос 1 000; хороший недорогой 707; лучший бюджетный 368 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat",
  "Aqvion Pro не из бюджетных: честно показать, что даёт доплата.")
R("Пылесос", "Контейнер пылесоса: как чистить колбу и фильтр", "Инструкция",
  "вертикальный пылесос с контейнером", 1212, 39, "А", "vac",
  "вертикальный пылесос без мешка 98 / 3",
  "Aerlyn", "kakoy-vertikalnyy-pylesos-vybrat", "")
R("Пылесос", "Лёгкий вертикальный пылесос: сколько он должен весить", "Как выбрать",
  "легкий вертикальный пылесос", 1129, 24, "А", "vac",
  "вертикальный пылесос моющий лёгкий 494 (И)",
  "Aerlyn, Aqvion Pro", "kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry",
  "Вес только из карточек.")
R("Пылесос", "Пылесос, который ложится на 180°: где это пригодится", "Гид",
  "моющий вертикальный пылесос 180", 956, None, "И", "wvac",
  "моющий пылесос вертикальный 180 градусов 429; наклон 180 353 (И)",
  "Aqvion Pro", "kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry",
  "Ложится ли Aqvion Pro на 180°, проверить. Если нет, тему заменить.")
R("Пылесос", "Чем заливать моющий пылесос: вода, средства и запреты", "Вопрос-ответ",
  "моющее средство для вертикального моющего пылесоса", 952, None, "И", "wvac",
  "вертикальный моющий пылесос моет горячей водой 349; вертикальный пылесос моющий горячей водой 349 (И)",
  "Aqvion Pro (электролизная вода без химии)", "pylesos-dlya-laminata-i-plitki",
  "Ответы сверить с инструкцией Aqvion Pro.")
R("Пылесос", "HEPA-фильтр в пылесосе: нужен ли он аллергикам", "Гид",
  "вертикальный пылесос с hepa фильтром", 522, 34, "А", "vac", "",
  "Aerlyn, Aqvion Pro", "vertikalnyy-pylesos-dlya-doma-s-zhivotnymi",
  "Есть ли HEPA у Aerlyn и Aqvion Pro, проверить по карточкам. Без медицинских обещаний.")
R("Пылесос", "Аккумулятор пылесоса: сколько служит и как его продлить", "Инструкция",
  "аккумулятор для моющего вертикального пылесоса", 466, None, "И", "cordless",
  "вертикальный пылесос со съёмным аккумулятором 612 / 53 (А)",
  "Aerlyn, Aqvion Pro", "kakoy-vertikalnyy-pylesos-vybrat",
  "Не повторять статью 07.12 о выборе по батарее, ссылкой на неё.")
R("Пылесос", "Стоит ли покупать моющий вертикальный пылесос", "Вопрос-ответ",
  "стоит ли покупать моющий вертикальный пылесос", 354, None, "И", "wvac",
  "вертикальный моющий пылесос стоит ли 466; стоит покупать моющий вертикальный пылесос 369 (И)",
  "Aqvion Pro", "moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat", "")
R("Пылесос", "Можно ли мыть паркет моющим пылесосом", "Вопрос-ответ",
  "моющий пылесос для паркета", 383, 48, "А", "wash",
  "моющий пылесос для ламината 1 356 / 119 (есть статья pylesos-dlya-laminata-i-plitki, ссылкой)",
  "Aqvion Pro", "pylesos-dlya-laminata-i-plitki; mozhno-li-myt-laminat-parovoj-shvabroj-i-kak-delat-eto-pravilno", "")
R("Пылесос", "Как почистить салон машины моющим пылесосом дома", "Инструкция",
  "вертикальный пылесос для автомобиля", 215, 3, "А", "wash", "",
  "Cleneo Pro (для дома и автомобиля)", "moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat", "")
R("Пылесос", "Уход за моющим пылесосом: валик, баки и фильтр", "Инструкция",
  "уход за моющим пылесосом", None, None, "—", "wvac", "",
  "Aqvion Pro, Cleneo Pro", "moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat",
  "Частоты нет в выгрузке. По инструкциям клиента.")
R("Пылесос", "Вертикальный пылесос плохо всасывает: 7 причин и решения", "Вопрос-ответ",
  "вертикальный пылесос плохо всасывает", None, None, "—", "vac", "",
  "Aerlyn, Aqvion Pro", "kakoy-vertikalnyy-pylesos-vybrat",
  "Частоты нет в выгрузке. Полезно для владельцев и ответов Алисы.")

# ---------- паровые швабры ----------
R("Паровая швабра", "Паровая швабра: отзывы владельцев, плюсы и минусы", "Отзывы",
  "паровая швабра отзывы", 4094, 264, "А", "steam", "",
  "EcoSteam Pro, SC-100 Max", "luchshie-parovye-shvabry-dlya-doma-rejting-modelej-luxhomm",
  "Только реальные отзывы с сайта и Ozon. Рейтинг швабр в блоге уже есть.", earliest=D(10))
R("Паровая швабра", "Пароочиститель или паровая швабра: что выбрать", "Сравнение",
  "пароочиститель швабра", 2841, 31, "А", "steam",
  "паровая швабра с ручным пароочистителем 43; ручная и напольная паровая швабра 8",
  "EcoSteam Pro, SC-100 Max", "kak-vybrat-parovuyu-shvabru",
  "Ручной режим есть у обеих (снимаются ручка и трубка), проверено 09.12 по FAQ и руководствам.", status="Черновик 09.12, WP 5683884")
R("Паровая швабра", "Какие полы можно мыть паром: таблица по покрытиям", "Гид",
  "паровая швабра для пола", 1388, 53, "А", "steam",
  "для линолеума 210 / 25; для плитки 153 / 3; для паркета 60 / 8; для керамогранита 24 / 5; с регулировкой пара 68 / 19",
  "SC-100 Max (уровень пара под насадку), EcoSteam Pro",
  "mozhno-li-myt-laminat-parovoj-shvabroj-i-kak-delat-eto-pravilno; parovaya-shvabra-chto-mozhno-chistit",
  "Ламинат уже отдельной статьёй: здесь коротко и ссылкой.")
R("Паровая швабра", "Как почистить ковёр паровой шваброй и не испортить ворс", "Инструкция",
  "паровая швабра для ковров", 473, 27, "А", "steam", "",
  "EcoSteam Pro (насадки для ковров), SC-100 Max", "kak-vybrat-parovuyu-shvabru",
  "Запрос на 4-й позиции: статья ссылается на страницу из выдачи и не перехватывает коммерческий запрос.")
R("Паровая швабра", "Мощная паровая швабра: что дают ватты, бары и градусы", "Гид",
  "мощная паровая швабра", 450, 14, "А", "steam",
  "паровая швабра 1500 вт 294 / 10; 5 бар 72 (позиция 9); 1800 вт 38 (позиция 2); нагрев 30 секунд 14 (позиция 7)",
  "SC-100 Max, EcoSteam Pro", "kak-vybrat-parovuyu-shvabru-dlya-kvartiry-i-chastnogo-doma",
  "Цифры мощности и давления только из карточек.")
R("Паровая швабра", "Как почистить диван паром дома и не испортить обивку", "Инструкция",
  "паровая швабра для мебели", 242, 11, "А", "steam", "",
  "EcoSteam Pro, Cleneo Pro (режим пара)", "moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat; parovaya-shvabra-chto-mozhno-chistit", "")
R("Паровая швабра", "Недорогая паровая швабра: что можно получить до 5 000 ₽", "Как выбрать",
  "паровая швабра недорого", 216, 10, "А", "steam", "паровая швабра цена 520 / 27",
  "EcoSteam Pro", "luchshie-parovye-shvabry-dlya-doma-rejting-modelej-luxhomm",
  "Цену EcoSteam Pro проверить в день публикации (07.12: 4 790 ₽).")
R("Паровая швабра", "Уборка ванной паром: налёт, плесень и сантехника", "Инструкция",
  "паровая швабра для ванной", 66, 15, "А", "steam", "",
  "EcoSteam Pro, SC-100 Max", "ochistka-mezhplitochnyh-shvov-parom; uborka-kuhni-parom", "")
R("Паровая швабра", "Можно ли мыть окна паровой шваброй", "Вопрос-ответ",
  "паровая швабра для мытья окон", 29, 8, "А", "steam", "",
  "EcoSteam Pro (скребок для окон), uClean Max", "parovaya-shvabra-chto-mozhno-chistit",
  "Позиция 78.")
R("Паровая швабра", "Паровая швабра оставляет разводы: причины и решения", "Вопрос-ответ",
  "паровая швабра оставляет разводы", None, None, "—", "steam", "",
  "EcoSteam Pro, SC-100 Max", "uhod-za-parovoy-shvabroy",
  "Частоты нет в выгрузке.")

# ---------- виброплатформы ----------
R("Виброплатформа", "Виброплатформа для похудения: работает ли и как заниматься", "Гид",
  "виброплатформа для похудения", 19400, 1901, "А", "vib", "",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом",
  "kak-pravilno-zanimatsya-na-vibroplatforme-novichku-uprazhneniya-i-rekomendatsii; vibroplatforma-ili-begovaya-dorozhka-chto-luchshe-dlya-domashnih-trenirovok",
  "Без обещаний похудения, выводы со ссылками на исследования.", fixed=D(7), status="Опубликована 07.12")
R("Виброплатформа", "Виброплатформа: отзывы покупателей, плюсы и минусы", "Отзывы",
  "виброплатформа отзывы", 7406, 1570, "А", "vib", "",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом", "kak-vybrat-vibroplatformu-dlya-doma",
  "Точная частота 1 570: высокий спрос. Только реальные отзывы с сайта и Ozon.", earliest=D(10))
R("Виброплатформа", "Упражнения на виброплатформе для женщин: ноги и ягодицы", "Инструкция",
  "виброплатформа для женщин", 2548, 4, "А", "vib",
  "виброплатформа для ног 227 / 25; для ягодиц 115 / 1",
  "uFit 2D Standard, uFit 2D Pro", "trenirovka-na-vibroplatforme-15-minut", "")
R("Виброплатформа", "Лучшие виброплатформы для дома: рейтинг и сравнение", "Рейтинг",
  "лучшая виброплатформа", 2126, 17, "А", "vib",
  "виброплатформа рейтинг 391 / 57; виброплатформа для дома 2 189 / 477 (есть kak-vybrat-vibroplatformu-dlya-doma)",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом", "kak-vybrat-vibroplatformu-dlya-doma; 2d-ili-3d-vibroplatforma-raznica",
  "Модели конкурентов от Ксюши или Насти.", earliest=D(11))
R("Виброплатформа", "Цена виброплатформы: от чего зависит и сколько стоит", "Гид",
  "виброплатформа цена", 1653, 71, "А", "vib", "виброплатформа недорого 67",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом", "2d-ili-3d-vibroplatforma-raznica",
  "Цены на день публикации.")
R("Виброплатформа", "Программа тренировок на виброплатформе на 4 недели", "Инструкция",
  "виброплатформа для тренировок", 963, 26, "А", "vib",
  "виброплатформа для фитнеса дома 32; для всего тела 19",
  "uFit 2D Standard, uFit 2D Pro", "pervye-trenirovki-na-vibroplatforme-doma; trenirovka-na-vibroplatforme-15-minut", "")
R("Виброплатформа", "Упражнения с эспандерами на виброплатформе: руки и спина", "Инструкция",
  "виброплатформа с эспандерами", 226, 34, "А", "vib", "",
  "3D с EMS и нагревом (эспандеры в комплекте)", "trenirovka-na-vibroplatforme-15-minut",
  "Есть ли эспандеры у uFit 2D, проверить.")
R("Виброплатформа", "Пресс на виброплатформе: упражнения и чего ждать", "Инструкция",
  "виброплатформа для пресса", 168, 3, "А", "vib", "",
  "uFit 2D Pro, 3D с EMS и нагревом", "vibroplatforma-s-ems-kak-rabotaet", "")
R("Виброплатформа", "Виброплатформа для мужчин: тренировки и нагрузка до 150 кг", "Инструкция",
  "виброплатформа для мужчин", 158, 7, "А", "vib",
  "виброплатформа до 150 кг 87 / 1 (позиция 5)",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом (все до 150 кг)", "kak-vybrat-vibroplatformu-dlya-doma", "")
R("Виброплатформа", "Виброплатформа как массажёр: восстановление после нагрузок", "Гид",
  "виброплатформа массажер", 149, 14, "А", "vib",
  "виброплатформа для мышц 105 / 3; вибрационный массажёр платформа 24; для снятия напряжения 6",
  "uFit 2D Pro (подогрев), 3D с EMS и нагревом", "vibroplatforma-s-ems-kak-rabotaet",
  "Без медицинских обещаний.")
R("Виброплатформа", "Виброплатформа: польза, вред и противопоказания", "Гид",
  "виброплатформа польза и вред", None, None, "—", "vib", "",
  "uFit 2D Standard, uFit 2D Pro, 3D с EMS и нагревом", "vibroplatforma-s-ems-kak-rabotaet; kak-pravilno-zanimatsya-na-vibroplatforme-novichku-uprazhneniya-i-rekomendatsii",
  "Частоты нет в выгрузке. Медицинские утверждения только со ссылками на источники, совет проконсультироваться с врачом.")

# ---------- мойщик окон ----------
R("Мойщик окон", "Робот для мойки окон: как работает и безопасен ли он", "Гид",
  "робот мойщик окон", None, None, "—", "win", "",
  "uClean Max", "parovaya-shvabra-chto-mozhno-chistit",
  "Частот по роботам-мойщикам в выгрузке нет: перед написанием проверить в Wordstat.")
R("Мойщик окон", "Как помыть окна зимой без разводов и наледи", "Сезон",
  "как помыть окна зимой", None, None, "—", "win", "",
  "uClean Max, EcoSteam Pro (скребок для окон)", "plan-generalnoy-uborki-kvartiry",
  "Частоты нет в выгрузке. До уборки перед Новым годом.", latest=D(21))

# ---------- подарки ----------
R("Подарки", "Что подарить мужу на Новый год: техника для дома и спорта", "Подарки",
  "что подарить мужу на новый год", None, None, "—", "сезонный спрос, нет в выгрузке", "",
  "3D с EMS и нагревом, AirChef Dual Pro, Caffio Professional, Cleneo Pro (салон машины)",
  "chto-podarit-na-novyj-god-tehnika-dlya-doma", "Успеть до сроков доставки.", latest=D(18))
R("Подарки", "Подарок коллеге до 5 000 ₽: полезная техника", "Подарки",
  "подарок коллеге на новый год", None, None, "—", "сезонный спрос, нет в выгрузке", "",
  "uFit 2D Standard, EcoSteam Pro", "chto-podarit-na-novyj-god-tehnika-dlya-doma; podarok-mame-po-byudzhetu",
  "Цены проверить в день публикации: AirChef на 07.12 дороже 5 000 ₽.", latest=D(21))
R("Подарки", "Подарочный сертификат на технику: когда он лучше подарка", "Подарки",
  "подарочный сертификат на технику", None, None, "—", "сезонный спрос, нет в выгрузке", "",
  "Подарочные сертификаты 5 000–30 000 ₽", "chto-podarit-na-novyj-god-tehnika-dlya-doma",
  "Уточнить у клиента, электронный ли сертификат и как быстро приходит.", fixed=D(27))

# ---------- расписание ----------
SLOTS = {D(7): 5, **{D(d): 4 for d in range(8, 31)}, D(31): 3}
assert sum(SLOTS.values()) == 100, sum(SLOTS.values())
assert len(ROWS) == 100, len(ROWS)

for r in ROWS:
    assert len(r["h1"]) <= 59, (len(r["h1"]), r["h1"])
    for v in r.values():
        if isinstance(v, str):
            assert "—" not in v or v == "—", v
            assert "премиал" not in v.lower() and "премиум" not in v.lower(), v
titles = [r["h1"] for r in ROWS]
assert len(set(titles)) == len(titles), "дубли заголовков"

sched = {d: [] for d in SLOTS}
pool = []
for r in ROWS:
    if r["fixed"]:
        sched[r["fixed"]].append(r)
    else:
        pool.append(r)
for d, rs in sched.items():
    assert len(rs) <= SLOTS[d], (d, len(rs))

prio = lambda r: r["base"] or 0
# равномерно по месяцу: у каждой статьи целевая позиция по её месту внутри категории (частые раньше)
days = sorted(SLOTS)
start = {}
acc = 0
for d in days:
    start[d] = acc
    acc += SLOTS[d]
bycat = {}
for r in pool:
    bycat.setdefault(r["cat"], []).append(r)
for cat, rs in bycat.items():
    rs.sort(key=lambda r: -prio(r))
    for i, r in enumerate(rs):
        t = (i + 0.5) / len(rs) * 100
        if r["earliest"]:
            t = max(t, start[r["earliest"]])
        if r["latest"]:
            t = min(t, start[r["latest"]] - 1)
        r["t"] = t
pool.sort(key=lambda r: r["t"])
for d in days:
    while len(sched[d]) < SLOTS[d]:
        cats = [x["cat"] for x in sched[d]]
        ok = [r for r in pool if (r["earliest"] is None or r["earliest"] <= d) and (r["latest"] is None or r["latest"] >= d)]
        assert ok, f"нечем заполнить {d}"
        urgent = [r for r in ok if r["latest"] == d]
        win = urgent or ok[:6]
        pick = min(win, key=lambda r: (cats.count(r["cat"]), r["t"]))
        sched[d].append(pick)
        pool.remove(pick)
assert not pool

WD = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
fmt = lambda n: "" if n is None else f"{n:,}".replace(",", " ")
out = []
for d in sorted(sched):
    for r in sorted(sched[d], key=lambda r: -prio(r)):
        r["date"] = d
        out.append(r)
for i, r in enumerate(out, 1):
    r["n"] = i

# ---------- xlsx ----------
HEAD = ["№", "Дата", "День", "Категория", "Заголовок записи (= H1 и title, до 59 знаков)", "Тип", "Главный запрос",
        "Частота базовая", "Частота точная «!»", "Источник", "ВЧ-кластер (базовая / точная)", "Доп. запросы (базовая / точная)",
        "Товары", "Ссылки на статьи блога", "Статус", "Комментарий"]
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "План 100 статей"
ws.append(HEAD)
for c in ws[1]:
    c.font = Font(bold=True)
    c.fill = PatternFill("solid", fgColor="DDD7C1")
    c.alignment = Alignment(wrap_text=True, vertical="top")
CATCOL = {"Аэрогриль": "F3EFE4", "Кофемашина": "EFEEEB", "Пылесос": "E6ECDD", "Паровая швабра": "E8E4DA",
          "Виброплатформа": "F1ECE0", "Мойщик окон": "ECEAE4", "Подарки": "F5F1E6", "Сезон": "F5F1E6"}
for r in out:
    ws.append([r["n"], r["date"].strftime("%d.%m"), WD[r["date"].weekday()], r["cat"], r["h1"], r["typ"], r["main"],
               r["base"], r["exact"], r["src"], r["k"], r["extra"], r["products"], r["links"], r["status"], r["comment"]])
    row = ws[ws.max_row]
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")
    row[3].fill = PatternFill("solid", fgColor=CATCOL.get(r["cat"], "FFFFFF"))
    if r["date"] == D(7):
        for c in row:
            c.fill = PatternFill("solid", fgColor="D9E2C4")
    for c in (row[7], row[8]):
        c.number_format = "# ##0"
for col, w in zip("ABCDEFGHIJKLMNOP", [5, 7, 5, 14, 46, 12, 30, 11, 10, 9, 26, 40, 30, 40, 22, 44]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "F2"
ws.auto_filter.ref = ws.dimensions

# сводка
s = wb.create_sheet("Сводка")
s.append(["Категория", "Статей", "С частотой главного запроса", "Сумма базовых частот главных запросов"])
for c in s[1]:
    c.font = Font(bold=True)
    c.fill = PatternFill("solid", fgColor="DDD7C1")
cats = []
for r in out:
    if r["cat"] not in cats:
        cats.append(r["cat"])
for cat in cats:
    rs = [r for r in out if r["cat"] == cat]
    s.append([cat, len(rs), sum(1 for r in rs if r["base"]), sum(r["base"] or 0 for r in rs)])
s.append(["Итого", len(out), sum(1 for r in out if r["base"]), sum(r["base"] or 0 for r in out)])
s.append([])
s.append(["Источник А: лист «Число запросов» таблицы агентства «План развития сайта» (Wordstat, базовая и точная)."])
s.append(["Источник И: research/semantika-vertikalnyj-moyushhij-pylesos.csv (Wordstat, только базовая)."])
s.append(["«—»: запроса нет в выгрузках, статья опирается на ВЧ-кластер своей категории; частоту проверить в Wordstat."])
for col, w in zip("ABCD", [22, 10, 26, 34]):
    s.column_dimensions[col].width = w
wb.save(os.path.join(OUT, "Luxhomme_plan-SEO-statej_2026-12.xlsx"))

# ---------- md ----------
lines = ["| № | Дата | Категория | Заголовок | Тип | Главный запрос | Баз. | Точн. | Ист. | Товары | Статус |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in out:
    lines.append(f"| {r['n']} | {r['date'].strftime('%d.%m')} {WD[r['date'].weekday()]} | {r['cat']} | {r['h1']} | {r['typ']} | "
                 f"{r['main']} | {fmt(r['base'])} | {fmt(r['exact'])} | {r['src']} | {r['products']} | {r['status']} |")
open(os.path.join(OUT, "table.md"), "w").write("\n".join(lines) + "\n")

# контроль
by_day = {}
for r in out:
    by_day.setdefault(r["date"], []).append(r["cat"])
print("статей:", len(out), "| с частотой:", sum(1 for r in out if r["base"]), "| без частоты:", sum(1 for r in out if not r["base"]))
for c in cats:
    print(f"  {c}: {sum(1 for r in out if r['cat'] == c)}")
for d in sorted(by_day):
    print(d.strftime("%d.%m"), len(by_day[d]), ", ".join(by_day[d]))

# json для PDF-графика
import json
json.dump([{k: (v.strftime("%Y-%m-%d") if isinstance(v, dt.date) else v) for k, v in r.items() if k != "t"} for r in out],
          open(os.path.join(OUT, "plan.json"), "w"), ensure_ascii=False, indent=1)
