# Медийка Ozon: новые креативы на смежные аудитории (10.12)

8 креативов: по одному на товар и одну смежную аудиторию, у каждого есть запасная аудитория. На каждый креатив два промпта для ChatGPT: горизонтальное фото для баннеров 2832×600 и 1080×450 и вертикальное для нативного 768×1024. Текст и логотип ChatGPT не рисует, их ставим поверх при сборке (см. «Как собираем»).

Аудитории, охваты и портреты взяты из выгрузки кабинета от 26.10 (`../guide/Luxhomme_Ozon-media_smezhnye-po-artikulam.xlsx`). Факты о товарах взяты с карточек luxhomme.store 10.12. Цены и скидки на баннерах не ставим: Ozon запрещает недостоверные цены, а цены меняются.

## Что меняем после прошлого теста

Видео ЧП на смежные аудитории (2 кампании на швабры, данные до 19.11): 17 741 показ, 50 кликов, CTR 0,28%, 6 253,56 ₽, 0 продаж. На встрече 07.12 кампанию отключили.

Гипотезы для нового теста:
- **Связь видна сразу.** На картинке рядом с нашим товаром стоит предмет из категории, которую человек купил: новая кухня, ламинат, корм и кошка, проектор, автомобиль.
- **Заголовок про ситуацию покупателя,** а не про товар вообще: «Обновили кухню?», «Шерсть на полу?».
- **В подзаголовке модель и 1–2 факта с карточки.**
- **Формат статичный:** баннер и нативный. Видео в этот тест не берем.

## Размеры Ozon

Правила Ozon (п. 3 и 7 «Политики размещения рекламы», performance-help.ozon.ru) сверены 20.10.2026. 10.12 повторно прочитать справку не удалось: страницы справки отрисовываются скриптами со st.ozone.ru, а этот домен закрыт в окружении. Перед загрузкой сверить с шаблоном в кабинете.

| Формат | Размер, px | Охранная область, px | Вес | Что идет в этот тест |
|---|---|---|---|---|
| Баннер: главная, поиск, каталог (сайт) | 2832×600 | 2100×570 по центру | до 150 КБ | да |
| Баннер: главная, поиск, каталог (приложение и мобильная версия) | 1080×450 | 1020×405 | до 120 КБ | да |
| Нативный 3:4 | 768×1024 | 768×921 | до 120 КБ | да; заголовок до 18 знаков и описание до 42 вводятся текстом в кабинете |
| Баннер «Заказ выполнен» (сайт) | 770×980 | 730×930 | до 150 КБ | можно собрать из вертикального фото |
| Баннер «Заказ выполнен» (приложение) | 1152×741 | 1100×700 | до 120 КБ | можно собрать из горизонтального фото |
| Оффервол (приложение) | 400×400 | 350×350 | до 100 КБ | нет |
| Видеобаннер | 16:9, до 1920×1080 | | до 50 МБ, MP4 H.264, до 30 с | нет |

Общие правила:
- **Метка «Реклама».** Правый верхний угол 295×105 px оставляем пустым.
- **Края десктопного баннера.** На 2832×600 боковые полосы по 366 px могут обрезаться.
- **Фон.** Только сплошной, прозрачный нельзя.
- **Запрещено:**
  - превосходная степень;
  - телефоны, URL и QR-коды;
  - фейковые кнопки;
  - недостоверные цены и скидки.

## Аудитории

Для всех кампаний:
- **Регионы:** 12, как в текущих кампаниях.
- **Исключения:** кто купил наши товары за 90 дней.
- **Автоаудитория:** выключена.
- **Не сужаем** аудитории меньше 1 млн по полу и гео. Пример: у «Ламината» 126 000 человек, из них Москва и МО 13% и женщины 47%. Если признаки независимы, сужение до Москвы и женщин оставит около 7 700 человек, и кампания почти не откроется.

| № | Товар (артикул) | Аудитория: категория в конструкторе | Действие, период | Охват 26.10 | Пол, возраст | Запасная аудитория (охват) |
|---|---|---|---|---|---|---|
| 1 | Паровая швабра EcoSteam Pro (SHVPAREKCHB2) | Ур. 2: Мебель для кухни | купили 1 раз за 3 мес. | 676 000 | Ж и М, 25–54 | Ур. 2: Подгузники и гигиена (3 326 000), Ж 25–44 |
| 2 | Аэрогриль AirChef Dual Pro (AEROGRIL2CHASHI) | Ур. 1: Детские товары | купили 1–5 раз | 24 501 000 | Ж 25–44 | размещение в Ур. 3: Форма для запекания, выпечки (5 027 000) |
| 3 | Виброплатформа uFit 2D Standard (VIPLATB) | Ур. 3: Фитнес-резинка | купили 1 раз за 2 мес. | 1 800 000 | Ж 25–44 | Ур. 3: Напольные весы (1 306 000), Ж 25–44 |
| 4 | Кофемашина CoffeeMaker Classic (COFMASHCAP4V1) | Ур. 2: Проекторы → Ур. 3: Проектор | купили за 365 дн. | 585 000 | Ж и М, 25–44 | Ур. 3: Электробритва, Триммер (6 539 000), М 18–44 |
| 5 | Сухой пылесос Aerlyn (VACCLDRY) | Ур. 2: Корма и лакомства для кошек и собак | купили 1–5 раз | 9 390 000 | Ж 25–44 | Ур. 2: Шлифовальные машины, Электродрели, Электропилы (2,4–3,8 млн), М 25–54 |
| 6 | Моющий пылесос Aqvion Pro (VACCLWASH) | Ур. 3: Ламинат | купили 1 раз за 2 мес. | 126 000 | Ж и М, 25–54 | Ур. 2: Корма и лакомства для кошек и собак (9 390 000), Ж 25–44 |
| 7 | Компактный моющий пылесос Cleneo Pro (VACCLCOMPACT) | Ур. 3: Набор автохимии | купили 1 раз за 2 мес. | 257 000 | Ж и М, 25–54 | Ур. 2: Диваны и кресла (1 211 000), Ж и М 25–54 |
| 8 | Рожковая кофемашина Caffio Professional (COFMASHROZH) | Кофе в капсулах (гипотеза) | купили за 90 дн. | нет в выгрузке, снять в конструкторе | Ж и М, 18–44 | Кофе молотый (снять охват) |

Портрет сегментов по выгрузке 26.10:
- мебель для кухни: Ж 51%;
- детские товары: Ж 52%, 25–34 лет 39%;
- фитнес-резинки: Ж 49%;
- проекторы: М 67%;
- корма: Ж 56%;
- ламинат: М 53%;
- автохимия: М 66%.

У Caffio в выгрузке смежных нет. Логика гипотезы: кто покупает капсулы, уже пьет кофе дома, а Caffio варит и капсулы, и молотый кофе.

**Порядок теста.** Первая волна: 6, 5, 7, 4. У этих артикулов лучший ДРР медийки Ozon в выгрузке 19.11:
- Aqvion 4,4%;
- Aerlyn 6,9%;
- Cleneo 9,0%;
- CoffeeMaker 10,5%.

Это в основном ретаргет, то есть карточки хорошо продают тем, кто до них дошел. Работают ли смежные аудитории, покажет только тест. Вторая волна: 1, 2, 3, 8.

**Стоп-правило как на ЧП:** через 3 дня CTR ниже 0,5% или 0 корзин, тогда выключаем. Бюджет и ставки решает Ираклий. На ЧП было 1 000 ₽ в день на кампанию, ставка 370 ₽ за 1 000 показов.

## Тексты

Баннер: заголовок и подзаголовок кладем на макет при сборке. Нативный: заголовок до 18 знаков и описание до 42 вводятся в кабинете, длина проверена скриптом.

| № | Баннер: заголовок | Баннер: подзаголовок | Нативный: заголовок | Нативный: описание | Заголовок для запасной аудитории |
|---|---|---|---|---|---|
| 1 | Обновили кухню? Мойте её паром | Паровая швабра EcoSteam Pro: пар за 30 секунд, 22 насадки | Пол на новой кухне (18) | EcoSteam Pro: пар за 30 секунд, 22 насадки (42) | Малыш ползает? Мойте пол паром |
| 2 | Ужин детям и взрослым сразу | Аэрогриль AirChef Dual Pro: две чаши, запахи не смешиваются | Два ужина сразу (15) | AirChef Dual Pro: две чаши, 7 и 5 л (35) | Курица и пирог в одном приборе |
| 3 | Резинки есть? Добавьте платформу | Виброплатформа uFit 2D: 5 программ, 180 скоростей, до 150 кг | Тренировка дома (15) | uFit 2D: 5 программ, 180 скоростей (34) | Тренируйтесь дома, когда удобно |
| 4 | Кино дома, капучино тоже | Кофемашина CoffeeMaker Classic: капсулы, чалды и молотый кофе | Капучино к фильму (17) | CoffeeMaker Classic: 19 бар и капучинатор (41) | Утренний кофе одной кнопкой |
| 5 | Шерсть на полу? Есть Aerlyn | Беспроводной пылесос: турбощётка вычёсывает шерсть питомцев | Шерсть с пола (13) | Aerlyn: турбощётка вычёсывает шерсть (36) | Насверлили? Пыль уберёт Aerlyn |
| 6 | Новый ламинат без ведра и тряпки | Aqvion Pro моет и пылесосит за один проход, без бытовой химии | Пол без ведра (13) | Aqvion Pro моет и пылесосит за один проход (42) | Следы лап? Моет и пылесосит разом |
| 7 | Салон машины и диван одним прибором | Компактный моющий пылесос Cleneo Pro: пар или распыление | Химчистка салона (16) | Cleneo Pro чистит паром салон и диван (37) | Пятно на диване? Чистим паром |
| 8 | Капсулы, молотый и капучино | Caffio Professional: капсулы, молотый кофе и чалды | Капучино дома (13) | Caffio: капсулы, молотый, автокапучинатор (41) | Молотый кофе? Варите эспрессо дома |

Откуда факты (карточки сайта 10.12):
- **EcoSteam Pro:** пар за 30 секунд, 22 насадки.
- **Dual Pro:** чаши 7 и 5 л, запахи не смешиваются.
- **uFit 2D:** 5 программ, 180 скоростей, до 150 кг.
- **CoffeeMaker Classic:** 19 бар, капсулы, чалды и молотый, капучинатор.
- **Aerlyn:** турбощётка вычёсывает шерсть питомцев.
- **Aqvion Pro:** моет и пылесосит за один проход, «без бытовой химии».
- **Cleneo Pro:** пар или распыление, дом и автомобиль.
- **Caffio:** молотый, капсулы, ESE, автоматический капучинатор.

Названия форматов капсул (Nespresso, Dolce Gusto) на баннер не выносим: чужие товарные знаки модерация Ozon может не пропустить.

## Как собираем

1. **ChatGPT.** На каждую картинку новый чат. Вставить промпт, в нем ссылка на товар и прямые ссылки на рендеры с сайта. Если ChatGPT ответит, что ссылки не открываются, прикрепить фото из архива `Luxhomme_Ozon-smezhnye-refs_2026-12.zip`: номер файла совпадает с номером креатива. Если товар вышел непохожим, написать: «Keep the appliance exactly as in the reference photo».
2. **Проверка.** Товар совпадает с рендером по форме, кнопкам, цвету и логотипу. Нет текста, чужих логотипов, лишних рук и искажений.
3. **Сборка (делаю я).** Готовые картинки присылаете в чат. Я собираю 2832×600, 1080×450 и 768×1024 (по желанию 770×980 и 1152×741) по гайдлайну 07.12:
   - фон #EFEEEB, зеленый #6B743F, текст #2A2A2A, шрифт Onest;
   - логотип «Luxhommè» без капса;
   - товар и текст внутри охранной области, угол «Реклама» пустой;
   - вес в пределах лимита.

Почему текст не делаем в ChatGPT: он ошибается в кириллице, искажает логотип и не отдает 2832×600. Модерация Ozon отклоняет макеты с опечатками.

Раскладка баннеров:
- **2832×600:** слева на сплошном фоне логотип, заголовок и подзаголовок, справа фото.
- **1080×450:** то же, текст слева, фото справа.
- **Нативный:** только фото, текст в кабинете.

Поэтому в горизонтальных промптах товар стоит в средней части кадра, а края спокойные.

---

## 1. EcoSteam Pro × Мебель для кухни

### 1А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè EcoSteam Pro steam mop.
Product page: https://luxhomme.store/products/ecosteam-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2017/10/SHvabra-EcoSteam-Pro-1a.jpg
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-76.png
Keep the exact shape, proportions, colours, controls and the small logo on the body: white body, dark smoky transparent water tank on the front, black handle grip, silver tube, white rectangular floor head. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: people who have just bought new kitchen furniture. The picture must instantly say "your new kitchen, cleaned with steam".

SCENE: a brand-new modern kitchen, installation just finished: light oak fronts, sand-coloured stone countertop, large light porcelain floor tiles. In the far corner a few flattened protective cardboard sheets lean neatly against the wall. Slightly left of centre the EcoSteam Pro steam mop stands on the floor in front of the cabinets, a light wisp of steam under the floor head, a shiny freshly cleaned strip on the tiles behind it. Soft daylight from a window on the right.

STYLE: sunlit Scandinavian interior like the reference photos: light oak, cream walls, olive-green accents, soft natural shadows. Palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A. Calm home-catalogue look, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the steam mop fully visible inside the box from 25% to 70% of the width and from 15% to 85% of the height, not cut by the frame;
- the mop is the main subject: large, sharp, well lit, at least 60% of the image height;
- left 20% and right 25%: calm continuation of the kitchen, no important objects;
- top and bottom 12%: only wall, cabinets and floor.

DO NOT: text, letters, numbers, captions, watermarks, price tags, buttons, other brands or logos, people, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```

### 1Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè EcoSteam Pro steam mop.
Product page: https://luxhomme.store/products/ecosteam-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2017/10/SHvabra-EcoSteam-Pro-1a.jpg
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-76.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, dark smoky transparent water tank, black handle grip, silver tube, white floor head. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: the same brand-new kitchen: light oak fronts, sand stone countertop, large light porcelain floor tiles, a few flattened protective cardboard sheets leaning in the corner. The EcoSteam Pro steam mop in the centre, floor head on the tiles with a light wisp of steam and a shiny clean strip behind it. Soft daylight.

STYLE: sunlit Scandinavian interior, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the mop fully inside the box from 15% to 85% of the width and from 12% to 88% of the height, at least 65% of the image height; top and bottom 10% calm background only.

DO NOT: text, letters, numbers, watermarks, price tags, buttons, other brands or logos, people, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```

## 2. AirChef Dual Pro × Детские товары

### 2А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè AirChef Dual Pro air fryer with two drawers.
Product page: https://luxhomme.store/products/airgrill-dual-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/07/oblozhka-3-5.png
https://luxhomme.store/wp-content/uploads/2026/07/aerogril-14-3.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, two stacked black drawers with windows, black vertical touch display on the side. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: parents who buy children's goods. The picture must say "dinner for the kids and for the adults at the same time".

SCENE: a warm family kitchen in the early evening, light oak island. Slightly left of centre on the island the AirChef Dual Pro with both drawers pulled out: the top drawer holds golden chicken nuggets and potato wedges, the bottom drawer holds salmon fillets with green beans and cherry tomatoes. In front of it a child's divided plate in pastel olive with a few nuggets and cucumber sticks, a small kids' cup with a straw, and next to it an adult plate with salmon and vegetables. Soft warm light from a window on the right.

STYLE: like the reference photos: light oak, cream walls, olive-green accents, soft natural shadows. Palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A. Appetising, real food, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the air fryer with both open drawers and the plates fully visible inside the box from 25% to 72% of the width and from 22% to 78% of the height, not cut by the frame;
- the air fryer is the main subject: large, sharp, at least 45% of the image height;
- left 20% and right 25%: calm continuation of the kitchen, no important objects;
- top and bottom 20%: only wall, cabinets and island surface.

DO NOT: text, letters, numbers on the display, captions, watermarks, price tags, buttons, other brands or logos, people, children, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```

### 2Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè AirChef Dual Pro air fryer with two drawers.
Product page: https://luxhomme.store/products/airgrill-dual-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/07/oblozhka-3-5.png
https://luxhomme.store/wp-content/uploads/2026/07/aerogril-14-3.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, two stacked black drawers with windows, black vertical touch display on the side. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: a warm family kitchen, light oak island. The AirChef Dual Pro in the centre with both drawers pulled out: golden chicken nuggets and potato wedges in the top drawer, salmon with green beans in the bottom drawer. In the foreground a child's divided plate in pastel olive with nuggets and cucumber sticks and a small kids' cup with a straw.

STYLE: light oak, cream walls, olive accents, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, appetising real food, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the air fryer and the plate fully inside the box from 12% to 88% of the width and from 15% to 85% of the height, air fryer at least 45% of the image height; top and bottom 12% calm background only.

DO NOT: text, letters, numbers on the display, watermarks, price tags, buttons, other brands or logos, people, children, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```

## 3. uFit 2D × Фитнес-резинки

### 3А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè uFit 2D Standard vibration plate.
Product page: https://luxhomme.store/products/ufit-2d
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2025/06/VMP-stranitsa-tovara-26-2-.png
https://luxhomme.store/wp-content/uploads/2025/06/VMP-stranitsa-tovara-54.png
Keep the exact shape, proportions, colours, controls and the small logo: white base, black textured top with massage nubs, small display at the front. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: people who already train at home with resistance bands. The picture must say "your home workout corner, one step further".

SCENE: a bright living-room corner in the morning, light oak floor, an olive-green yoga mat. Slightly left of centre on the mat the uFit 2D vibration plate, two fabric resistance loop bands (olive and sand) lying on its edge, a rolled cream towel and a glass water bottle next to it. A sofa softly blurred in the background, sunlight from a large window on the right.

STYLE: like the reference photos: sunlit Scandinavian interior, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the vibration plate and the bands fully visible inside the box from 25% to 70% of the width and from 25% to 78% of the height, not cut by the frame;
- the plate is the main subject: large and sharp, seen from a slightly high front angle;
- left 20% and right 25%: calm room, no important objects;
- top and bottom 20%: only wall and floor.

DO NOT: text, letters, numbers on the display, captions, watermarks, price tags, buttons, other brands or logos, people, bodies, faces, hands, feet, before/after hints, cartoon or 3D-render look, changes to the product design.
```

### 3Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè uFit 2D Standard vibration plate.
Product page: https://luxhomme.store/products/ufit-2d
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2025/06/VMP-stranitsa-tovara-26-2-.png
https://luxhomme.store/wp-content/uploads/2025/06/VMP-stranitsa-tovara-54.png
Keep the exact shape, proportions, colours, controls and the small logo: white base, black textured top with massage nubs, small display at the front. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: top-down view at a slight angle: an olive-green yoga mat on a light oak floor, the uFit 2D plate in the centre, two fabric resistance loop bands (olive and sand), a rolled cream towel and a glass water bottle around it. Morning sunlight with soft window shadows.

STYLE: palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, calm and clean, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the plate and the bands fully inside the box from 10% to 90% of the width and from 18% to 82% of the height; top and bottom 12% floor only.

DO NOT: text, letters, numbers on the display, watermarks, price tags, buttons, other brands or logos, people, bodies, faces, hands, feet, cartoon or 3D-render look, changes to the product design.
```

## 4. CoffeeMaker Classic × Проекторы

### 4А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè CoffeeMaker Classic capsule coffee machine.
Product page: https://luxhomme.store/products/coffee
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-19.png
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-23.png
Keep the exact shape, proportions, colours, controls and the small logo: tall compact body, black front, brushed steel sides, lid on top. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: people who bought a home projector. The picture must say "movie night at home, with real cappuccino".

SCENE: a cosy living room in the evening. On the left wall a soft warm projected image, blurred and abstract (warm sunset colours, not a recognisable film), projected by a small white home projector without logos standing on a shelf. Slightly right of centre, on a light oak sideboard in the foreground, the CoffeeMaker Classic lit by a warm table lamp, a glass cup of cappuccino with thick milk foam under the spout, next to it a bowl of popcorn and a folded olive-green blanket. Warm evening light, the coffee machine is clearly lit and sharp.

STYLE: cosy Scandinavian interior, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, warm lamp light, soft shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the coffee machine, the cup and the popcorn fully visible inside the box from 30% to 72% of the width and from 22% to 78% of the height, not cut by the frame;
- the coffee machine is the main subject: large, sharp, at least 45% of the image height;
- the projected image on the wall stays in the left part, blurred;
- right 25%: calm dark room; top and bottom 20%: wall and sideboard only.

DO NOT: text, letters, numbers, subtitles, recognisable film frames, captions, watermarks, price tags, buttons, other brands or logos (also on the projector and capsules), people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

### 4Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè CoffeeMaker Classic capsule coffee machine.
Product page: https://luxhomme.store/products/coffee
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-19.png
https://luxhomme.store/wp-content/uploads/2017/10/VMP-stranitsa-tovara-23.png
Keep the exact shape, proportions, colours, controls and the small logo: tall compact body, black front, brushed steel sides, lid on top. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: evening living room. In the background a soft blurred warm projected image on the wall (abstract, not a recognisable film). In the foreground on a light oak sideboard the CoffeeMaker Classic lit by a warm lamp, a glass cup of cappuccino under the spout, a bowl of popcorn beside it.

STYLE: cosy, warm lamp light, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the coffee machine and the cup fully inside the box from 15% to 85% of the width and from 18% to 85% of the height, machine at least 50% of the image height; top and bottom 12% calm background only.

DO NOT: text, letters, numbers, subtitles, recognisable film frames, watermarks, price tags, buttons, other brands or logos, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

## 5. Aerlyn × Корма для кошек и собак

### 5А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè Aerlyn cordless stick vacuum.
Product page: https://luxhomme.store/products/vertikalnyj-suhoj-pylesos-aerlyn
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/06/VMP-stranitsa-tovara-98.png
https://luxhomme.store/wp-content/uploads/2026/06/VMP-stranitsa-tovara-103.png
Keep the exact shape, proportions, colours, controls and the small logo: white and dark grey body with a round motor and dust cup, silver tube, white floor head with a soft green light at the front. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: cat and dog owners. The picture must say "pet hair on the floor is no longer a problem".

SCENE: a bright living room. A fluffy ginger cat lies calmly on a sand-coloured rug in the background on the right. On the light oak floor near the rug: pet hair and a few dry food crumbs next to a ceramic pet bowl. Slightly left of centre the Aerlyn vacuum is cleaning: behind the floor head a perfectly clean strip of floor, in front of it the hair and crumbs, the green light at the front of the floor head glowing softly. Sunlight from a window.

STYLE: like the reference photos: sunlit Scandinavian interior, light oak, olive-green sofa, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the vacuum fully visible inside the box from 25% to 65% of the width and from 12% to 88% of the height, not cut by the frame; the cat inside 55% to 75% of the width;
- the vacuum is the main subject: large and sharp;
- left 20% and right 20%: calm room, no important objects;
- top 10% and bottom 10%: only wall and floor.

DO NOT: text, letters, numbers, captions, watermarks, price tags, buttons, other brands or logos, pet food packaging with prints, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

### 5Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè Aerlyn cordless stick vacuum.
Product page: https://luxhomme.store/products/vertikalnyj-suhoj-pylesos-aerlyn
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/06/VMP-stranitsa-tovara-98.png
https://luxhomme.store/wp-content/uploads/2026/06/VMP-stranitsa-tovara-103.png
Keep the exact shape, proportions, colours, controls and the small logo: white and dark grey body with a round motor and dust cup, silver tube, white floor head with a soft green light. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: the Aerlyn vacuum stands in the centre on a light oak floor, its floor head next to a sand-coloured rug; a clean strip behind the floor head, a little pet hair in front of it. A fluffy ginger cat sits at the edge of the rug and looks at the vacuum calmly. Sunlight from a window.

STYLE: palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the whole vacuum and the cat inside the box from 12% to 88% of the width and from 10% to 90% of the height; vacuum at least 75% of the image height; top and bottom 8% calm background only.

DO NOT: text, letters, numbers, watermarks, price tags, buttons, other brands or logos, pet food packaging with prints, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

## 6. Aqvion Pro × Ламинат

### 6А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè Aqvion Pro cordless wet-and-dry floor washer.
Product page: https://luxhomme.store/products/vertikalnyj-moyushhij-pylesos-aqvion-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-12.png
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-15.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, dark smoky transparent tank on the body, black handle, white floor head with a soft blue light strip. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: people who have just bought laminate flooring. The picture must say "your new laminate, washed without a bucket and a rag".

SCENE: a bright living room right after renovation: freshly laid light oak laminate, new white skirting boards, cream walls. Near the far wall two closed plain cardboard boxes of laminate and a few spare planks stacked neatly (no labels). Slightly left of centre the Aqvion Pro washes the floor: behind the floor head a slightly glossy clean strip, the blue light strip glowing softly. An olive-green armchair partly visible at the right edge, soft daylight from a large window.

STYLE: like the reference photos: sunlit Scandinavian interior, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the washer fully visible inside the box from 28% to 62% of the width and from 12% to 88% of the height, not cut by the frame; the laminate boxes inside 60% to 75% of the width;
- the washer is the main subject: large and sharp;
- left 20% and right 22%: calm room, no important objects;
- top and bottom 10%: wall and floor only.

DO NOT: text, letters, numbers, labels on boxes, captions, watermarks, price tags, buttons, other brands or logos, buckets, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

### 6Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè Aqvion Pro cordless wet-and-dry floor washer.
Product page: https://luxhomme.store/products/vertikalnyj-moyushhij-pylesos-aqvion-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-12.png
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-15.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, dark smoky transparent tank, black handle, white floor head with a soft blue light strip. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: the Aqvion Pro in the centre on freshly laid light oak laminate with new white skirting boards; a slightly glossy clean strip behind the floor head; in the background two plain cardboard laminate boxes and a few spare planks stacked neatly. Soft daylight.

STYLE: palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the whole washer inside the box from 15% to 85% of the width and from 10% to 90% of the height, at least 75% of the image height; top and bottom 8% calm background only.

DO NOT: text, letters, numbers, labels on boxes, watermarks, price tags, buttons, other brands or logos, buckets, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

## 7. Cleneo Pro × Набор автохимии

### 7А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè Cleneo Pro compact carpet and upholstery cleaner with steam.
Product page: https://luxhomme.store/products/kompaktnyj-moyushhij-pylesos-cleneo-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-1-2.png
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-79.png
Keep the exact shape, proportions, colours, controls and the small logo: box-shaped champagne-beige body, dark smoky transparent top part with a carry handle, black flexible hose with a clear nozzle. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: drivers who buy car-care kits and clean their car themselves. The picture must say "one device cleans the car interior and the sofa at home".

SCENE: a clean, bright private garage with light grey walls and warm light. The rear door of a modern dark grey car is open, showing a light beige fabric rear seat: the left half of the seat cushion is already clean and bright, the right half still has a faded coffee stain. The Cleneo Pro stands on the clean garage floor right next to the open door, its black hose with the clear nozzle resting on the seat at the border of the stain. On a shelf in the background a few plain car-care bottles without labels.

STYLE: clean and bright, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the cleaner, the hose and the seat fully visible inside the box from 25% to 72% of the width and from 22% to 80% of the height, not cut by the frame;
- the cleaner is the main subject: large, sharp, in the foreground;
- left 20% and right 25%: calm garage wall and car body, no important objects;
- top and bottom 18%: wall, car roof edge and floor only.

DO NOT: text, letters, numbers, licence plates, car brand badges, labels on bottles, captions, watermarks, price tags, buttons, other brands or logos, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

### 7Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè Cleneo Pro compact carpet and upholstery cleaner with steam.
Product page: https://luxhomme.store/products/kompaktnyj-moyushhij-pylesos-cleneo-pro
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-1-2.png
https://luxhomme.store/wp-content/uploads/2026/05/VMP-stranitsa-tovara-79.png
Keep the exact shape, proportions, colours, controls and the small logo: box-shaped champagne-beige body, dark smoky transparent top part with a carry handle, black flexible hose with a clear nozzle. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: view from outside into the open rear door of a modern dark grey car in a bright garage: a light beige fabric rear seat, half already clean, half with a faded coffee stain. The Cleneo Pro stands on the garage floor in the foreground, its hose leading up to the seat.

STYLE: clean and bright, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the cleaner and the seat inside the box from 10% to 90% of the width and from 15% to 85% of the height; the cleaner in the lower half, at least 30% of the image height; top and bottom 10% calm background only.

DO NOT: text, letters, numbers, licence plates, car brand badges, labels, watermarks, price tags, buttons, other brands or logos, people, faces, hands, cartoon or 3D-render look, changes to the product design.
```

Для запасной аудитории «Диваны и кресла» новое фото не нужно: на карточке уже есть сцена с диваном (`VMP-stranitsa-tovara-79.png`), заголовок «Пятно на диване? Чистим паром».

## 8. Caffio Professional × Кофе в капсулах (гипотеза)

### 8А. Горизонтальное фото (баннеры)
```
Create a photorealistic advertising photo, landscape 3:2 (1536×1024), no text.

PRODUCT: Luxhommè Caffio Professional espresso machine.
Product page: https://luxhomme.store/products/caffio-professional
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/09/Caffio-Professional-1.7.png
https://luxhomme.store/wp-content/uploads/2026/09/Caffio-Professional-22.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, black touch screen on the front, walnut wooden portafilter handle, transparent milk container on the right side. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

AUDIENCE: people who regularly buy coffee capsules or ground coffee. The picture must say "capsules, ground coffee and real cappuccino in one machine".

SCENE: a bright kitchen in the morning, light oak counter against a sand-coloured tiled wall. Slightly left of centre the Caffio Professional making a cappuccino: a glass cup with thick milk foam under the spout. To the left of it a small open plain box with metallic coffee capsules (no prints), a few paper coffee pods, and a kraft paper bag of ground coffee with a small wooden scoop. A second cup of cappuccino stands in front. Soft daylight from the right.

STYLE: like the reference photos: light oak, cream and sand tones, olive-green accents, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, soft natural shadows, sharp product.

FRAMING (the photo will be cropped to wide banners 2.6:1 and 1.2:1; the headline goes outside the photo):
- the machine, the capsules, the bag and both cups fully visible inside the box from 22% to 72% of the width and from 22% to 78% of the height, not cut by the frame;
- the machine is the main subject: large, sharp, at least 45% of the image height;
- left 18% and right 25%: calm wall and counter, no important objects;
- top and bottom 20%: wall and counter only.

DO NOT: text, letters, readable numbers on the screen, captions, watermarks, price tags, buttons, other brands or logos, prints on capsules and bags, people, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```

### 8Б. Вертикальное фото (нативный)
```
Create a photorealistic advertising photo, portrait 2:3 (1024×1536), no text.

PRODUCT: Luxhommè Caffio Professional espresso machine.
Product page: https://luxhomme.store/products/caffio-professional
Reference photos, open them and copy the product exactly:
https://luxhomme.store/wp-content/uploads/2026/09/Caffio-Professional-1.7.png
https://luxhomme.store/wp-content/uploads/2026/09/Caffio-Professional-22.png
Keep the exact shape, proportions, colours, controls and the small logo: white body, black touch screen on the front, walnut wooden portafilter handle, transparent milk container on the right side. Do not redesign it. If you cannot open the links, tell me and I will attach the photo.

SCENE: the Caffio Professional in the centre on a light oak counter, a glass cup of cappuccino under the spout; in the foreground a small open plain box of metallic capsules without prints, a few paper coffee pods and a kraft bag of ground coffee with a wooden scoop.

STYLE: bright morning kitchen, palette cream #EFEEEB, sand #DDD7C1, olive #6B743F, charcoal #2A2A2A, sharp product.

FRAMING (will be cropped to 3:4 and 4:5): the machine and the coffee items inside the box from 12% to 88% of the width and from 15% to 85% of the height, machine at least 45% of the image height; top and bottom 12% calm background only.

DO NOT: text, letters, readable numbers on the screen, watermarks, price tags, buttons, other brands or logos, prints on capsules and bags, people, faces, hands, cartoon or 3D-render look, extra appliances, changes to the product design.
```
