# Статьи блога, декабрь 2026 (план 100 статей)

План и график: `../../blog-plan-2026-12/README.md`. Тексты в HTML, в начале каждого файла служебная таблица (дата, URL, H1 и title, отрывок, запросы, что проверить). Она не публикуется.

Google Drive: папка «Luxhommè: статьи блога (декабрь 2026, 100 статей)», https://drive.google.com/drive/folders/1xVJjFYy3lfyk8Per7OukpsSlOBIoMS1R

Опубликованы 07.12 в 15:49 (по команде, с обложками). Google Docs содержат текст до сверки 07.12: актуальная версия в HTML-исходниках и на сайте.

## 07.12

| Файл | URL | Google Doc |
|---|---|---|
| `01_besprovodnoj-vertikalnyj-pylesos-batareya.html` | /blog/besprovodnoj-vertikalnyj-pylesos-kak-vybrat-po-bataree | https://docs.google.com/document/d/1DRi-emreRaQ3vU0qdRc-L_4vIiVtJ6qEn92JbVq3pkY/edit |
| `02_parovaya-shvabra-polza-i-vred.html` | /blog/parovaya-shvabra-polza-i-vred | https://docs.google.com/document/d/1sc36WIWIfyWThIsnftY3zdC2Z7w-MPmk1jnTBrwJhRY/edit |
| `03_vibroplatforma-dlya-pohudeniya.html` | /blog/vibroplatforma-dlya-pohudeniya | https://docs.google.com/document/d/1dGJvq5BjA-bgt7QDpZYrC2LyihrsNhn0-yMYWOVx0_0/edit |
| `04_kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald.html` | /blog/kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald | https://docs.google.com/document/d/16G7yeEMudwZ-Zvf7K0ecJiMUm7Rhzi-XDIjTEnfwBlc/edit |
| `05_chto-takoe-aerogril.html` | /blog/chto-takoe-aerogril | https://docs.google.com/document/d/1cNhyrh9Vr6Irr_DnPxUiu83_PxmL6-EqitbA4KbKDOI/edit |

Цены в текстах на 07.12 (каталог сайта). Все ссылки на статьи блога и товары проверены по живому сайту 07.12.

## Что проверить перед публикацией

- Пылесос: характеристики Aerlyn и Aqvion Pro взяты из снимка сайта 09.10 (`direct/scripts/content.py`), сверить с карточками.
- Кофемашины: у CoffeeMaker Classic и Caffio Professional Nespresso это формат Original (Vertuo не подходит)? Какие адаптеры в комплекте? Уточнить у клиента.
- Аэрогриль: мощность AirChef нигде не указана, в тексте её нет. Wi‑Fi не упоминаем.
- Виброплатформа: противопоказания и 10–20 минут по инструкции uFit, исследования со ссылками в тексте.
- Строку про NEWYEAR20 в конце каждой статьи убрать 01.01.
- После публикации отправить URL на переобход в Яндекс Вебмастере.

## Вёрстка в WordPress (07.12)

| Статья | Черновик WP | Превью |
|---|---|---|
| Беспроводной вертикальный пылесос: как выбрать по батарее | 5683811: https://luxhomme.store/wp-admin/post.php?post=5683811&action=edit | `previews/preview_01_*` |
| Паровая швабра: польза и вред, кому она подходит | 5683812: https://luxhomme.store/wp-admin/post.php?post=5683812&action=edit | `previews/preview_02_*` |
| Виброплатформа для похудения: работает ли и как заниматься | 5683813: https://luxhomme.store/wp-admin/post.php?post=5683813&action=edit | `previews/preview_03_*` |
| Кофемашина для капсул Nespresso, Dolce Gusto и чалд | 5683814: https://luxhomme.store/wp-admin/post.php?post=5683814&action=edit | `previews/preview_04_*` |
| Что такое аэрогриль и как он работает: плюсы и минусы | 5683815: https://luxhomme.store/wp-admin/post.php?post=5683815&action=edit | `previews/preview_05_*` |

- Сборка: `python3 -I wp/build_posts.py <1-5|all> [--draft]`. Берёт текст из HTML-исходника статьи, верстает блоками `../2026-11/wp/lux_blog.py` (фирменный стиль, как статьи ноября). Без `--draft` только собирает `wp/post_0X.json`, с `--draft` обновляет черновик. Опубликованную запись скрипт не трогает.
- Добавлено к тексту: блок «Если коротко» с ценами, содержание, карточки товаров в разделе сравнения, тёмный блок NEWYEAR20 перед «Частыми вопросами» (вместо строки в конце текста).
- Цены в таблицах и карточках из каталога в момент сборки: перед публикацией пересобрать с `--draft`. Товары не в наличии в карточки не попадают.
- Строки таблиц с пустой ячейкой не выводятся: «В комплекте» в статье 03 (у 2D Pro нет данных), «Мощность» в статье 05 (мощность AirChef на сайте не указана).
- Обложек пока нет (featured_media 0). Промпты для ChatGPT: `covers/PROMPTS.md`. Готовую картинку обрезать до 2400×1000, JPG до 400 КБ, загрузить в медиатеку, прописать `cover` в конфиг статьи в `wp/build_posts.py` и пересобрать с `--draft`.
- Превью сняты с витрины: опубликованная статья ко Дню матери с подменённым текстом (`wp/preview_shots.js`, `node wp/preview_shots.js wp/post_0X.json placeholder <префикс>`). Дата в шапке от той статьи, вместо обложки заглушка.
- Перед публикацией: обложки, пункты из «Что проверить», пересборка цен. После публикации отправить URL на переобход в Яндекс Вебмастере. 01.01 убрать блок NEWYEAR20 (`promo=False` в `build()`) и обновить записи.

## Публикация 07.12

| Статья | URL | Запись WP | Обложка (медиатека) |
|---|---|---|---|
| Беспроводной вертикальный пылесос: как выбрать по батарее | https://luxhomme.store/blog/besprovodnoj-vertikalnyj-pylesos-kak-vybrat-po-bataree | 5683811 | 5683824 |
| Паровая швабра: польза и вред, кому она подходит | https://luxhomme.store/blog/parovaya-shvabra-polza-i-vred | 5683812 | 5683825 |
| Виброплатформа для похудения: работает ли и как заниматься | https://luxhomme.store/blog/vibroplatforma-dlya-pohudeniya | 5683813 | 5683826 |
| Кофемашина для капсул Nespresso, Dolce Gusto и чалд | https://luxhomme.store/blog/kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald | 5683814 | 5683827 |
| Что такое аэрогриль и как он работает: плюсы и минусы | https://luxhomme.store/blog/chto-takoe-aerogril | 5683815 | 5683828 |

- Обложки: ChatGPT по `covers/PROMPTS.md`, обрезка 1536×640 из 1536×1024 и увеличение до 2400×1000 (`covers/*-cover.jpg`). На обложке виброплатформ размыты искажённые надписи логотипа. Загрузка: `wp/upload_covers.py` (alt и название), id в `wp/covers.json`.
- Публикация: `wp/publish.py <1-5>` (проверяет статус draft, свободный адрес и обложку). Проверено на витрине: код 200, H1, title, обложка, текст.
- Перед публикацией тексты сверены с таблицами характеристик на карточках товаров (07.12): в статье о пылесосах добавлены напряжение 25,9 В, Вт·ч, время зарядки, площадь уборки, время работы Aqvion Pro по режимам (28 минут на максимуме, 55–60 в Eco), вес Aerlyn исправлен на 2,35 кг; паровая швабра: подача пара «до 30 г/мин в усиленном режиме»; кофемашины: Caffio 20 бар, у CoffeeMaker ручной капучинатор; аэрогриль: мощность AirChef 1 500 Вт, строки «Температура» и «Таймер» убраны.
- Пересборка опубликованных статей через `build_posts.py --draft` не сработает (save_draft не трогает опубликованные записи). Цены и блок NEWYEAR20 01.01 обновлять через `update_published` из `lux_blog.py`, по команде.
- Отправить 5 URL на переобход в Яндекс Вебмастере.

## Расхождения на карточках товаров (07.12, уточнить у клиента)

- AirChef 5,5 л: в описании 35–200 °C и таймер 1–60 минут, в таблице характеристик 30–220 °C и до 8 часов (1–480 мин). Опубликованные статьи «Подарок маме по бюджету» (5683486) и «Что подарить на Новый год 2027» (5683487) пишут по таблице характеристик (30–220 °C, 8 часов). В статье «Что такое аэрогриль» температура и таймер AirChef не указаны до подтверждения.
- Aerlyn: в описании «резервуар для воды 0,8 л», в характеристиках пылесборник 0,8 л и бак чистой воды 330 мл.
- EcoSteam Pro: в описании «30 г/мин», в характеристиках 18–20 г/мин (базовая) и 25–30 (усиленная).

## 08.12: пять статей (опубликованы 08.12 в 09:01 по команде, с обложками)

Взяты №6, 7, 9 (08.12) и №10, 11 (09.12) из плана. №8 «Виброплатформа uFit: как включить, режимы и музыка» уже лежит черновиком 5683614 и ждёт раздела о Bluetooth, поэтому её не трогал.

| № плана | Файл | URL | Запись WP | Превью |
|---|---|---|---|---|
| 6 | `06_kak-myt-poly-moyushhim-pylesosom.html` | /blog/kak-myt-poly-moyushhim-pylesosom | 5683854: https://luxhomme.store/wp-admin/post.php?post=5683854&action=edit | `previews/preview_06_*` |
| 7 | `07_cena-kofemashiny-dlya-doma.html` | /blog/cena-kofemashiny-dlya-doma | 5683855: https://luxhomme.store/wp-admin/post.php?post=5683855&action=edit | `previews/preview_07_*` |
| 9 | `08_chto-podarit-zhene-na-novyj-god.html` | /blog/chto-podarit-zhene-na-novyj-god | 5683856: https://luxhomme.store/wp-admin/post.php?post=5683856&action=edit | `previews/preview_08_*` |
| 10 | `09_besprovodnoj-moyushhij-pylesos-plyusy-i-minusy.html` | /blog/besprovodnoj-moyushhij-pylesos-plyusy-i-minusy | 5683857: https://luxhomme.store/wp-admin/post.php?post=5683857&action=edit | `previews/preview_09_*` |
| 11 | `10_cena-aerogrilya.html` | /blog/cena-aerogrilya | 5683858: https://luxhomme.store/wp-admin/post.php?post=5683858&action=edit | `previews/preview_10_*` |

- Факты сверены 08.12 с таблицами характеристик и FAQ на карточках товаров, для Aqvion Pro ещё с руководством (PDF на карточке). Что именно сверено, в служебной таблице каждого файла.
- Сборка: `python3 -I wp/build_posts.py <6-10|all> [--draft]`. В статье 08 новогоднее оформление (`theme=NY`) и карточки товаров в 4 разделах.
- Рыночных диапазонов цен в статьях 07 и 10 нет: поиск 08.12 не дал надёжных данных с датой. Сравнение только по моделям сайта, цены из каталога при сборке.
- AirChef: температура, таймер и управление с телефона не указаны (расхождение на карточке, см. ниже).
- Обложки: промпты `covers/PROMPTS_2026-12-08.md`, фото товаров для ChatGPT в архиве `luxhomme-covers-refs-0812.zip` (передан в чат). Загрузка: `wp/upload_covers.py` (имена файлов и alt 06–10 уже прописаны, загружает только те обложки, что лежат в `covers/`).
- Перед публикацией: обложки, пересборка цен с `--draft`, публикация по команде. В статью 09 после публикации 06 добавить ссылку на «Как мыть полы моющим пылесосом». После публикации отправить URL на переобход в Вебмастере. 01.01 убрать блок NEWYEAR20.

## Публикация 08.12

| № плана | Статья | URL | Запись WP | Обложка (медиатека) |
|---|---|---|---|---|
| 6 | Как мыть полы моющим пылесосом: порядок и 7 ошибок | https://luxhomme.store/blog/kak-myt-poly-moyushhim-pylesosom | 5683854 | 5683859 |
| 7 | Цена кофемашины для дома: сколько стоит хорошая | https://luxhomme.store/blog/cena-kofemashiny-dlya-doma | 5683855 | 5683860 |
| 9 | Что подарить жене на Новый год: полезная техника | https://luxhomme.store/blog/chto-podarit-zhene-na-novyj-god | 5683856 | 5683861 |
| 10 | Беспроводной моющий пылесос: плюсы и минусы для квартиры | https://luxhomme.store/blog/besprovodnoj-moyushhij-pylesos-plyusy-i-minusy | 5683857 | 5683862 |
| 11 | Цена аэрогриля: сколько стоит хороший и за что вы платите | https://luxhomme.store/blog/cena-aerogrilya | 5683858 | 5683863 |

- Обложки: ChatGPT по `covers/PROMPTS_2026-12-08.md`, обрезка 1536×640 из 1536×1024 (сдвиг по высоте под технику) и увеличение до 2400×1000, JPG 235–387 КБ. Размыты искаженные надписи логотипа на Cleneo Pro (обложка 09) и на крышке AirChef (обложка 10). На ПК шапка 3,45:1 режет верх ручки и щетку пылесоса на обложках 06 и 09, на телефоне пылесос виден целиком.
- В статью 09 перед публикацией добавлена ссылка на статью 06 (раздел «Минусы», про мытье баков).
- Перед публикацией пересобраны цены из каталога (`build_posts.py 6..10 --draft`). «Подарки до 10 000 ₽» в статье 08 сверены: CoffeeMaker Classic 8 592, AirChef 5 074, EcoSteam Pro 4 788, uFit 2D Standard 4 661 ₽.
- Проверено на витрине 08.12: код 200, title, H1, canonical, обложка, блок NEWYEAR20; 36 внутренних ссылок на статьи и товары отдают 200.
- Отправить 5 URL на переобход в Яндекс Вебмастере. 01.01 убрать блок NEWYEAR20 через `update_published`.

## 08.12: что осталось, сделано

- Переобход: API Вебмастера отсюда недоступен, задача для виджета `../reindex-2026-12-08/widget-pereobhod-statej.md` (11 статей 07–08.12 и /blog в Вебмастере, запрос индексирования в Search Console, чтение отчётов о sitemap).
- В `/sitemap.xml` 08.12 16 адресов, товаров 0 (07.12 было 35, из них 19 товаров), статей 0. Задача разработчику, подробности в той же задаче для виджета.
- Снятие NEWYEAR20: `wp/remove_promo.py`. Без ключей проверяет, что все опубликованные статьи декабря пересобираются без промокода (прогон 08.12: 10 из 10, на сайте блок есть во всех 10). С `--apply` обновляет записи, раньше 01.01.2027 по МСК не запускается. Новые статьи с 09.12 попадут в список сами, если опубликованы через `publish.py`.

## 09.12: пять статей (опубликованы 09.12)

Взяты №12, 13, 15, 17 и 19 из плана. Статьи-отзывы №14 и 16 пропущены: нужна выгрузка реальных отзывов.

| № плана | Файл | URL | Запись WP | Превью |
|---|---|---|---|---|
| 12 | `11_kofemashina-dlya-ofisa.html` | https://luxhomme.store/blog/kofemashina-dlya-ofisa | 5683883 | `previews/preview_11_*` |
| 13 | `12_paroochistitel-ili-parovaya-shvabra.html` | https://luxhomme.store/blog/paroochistitel-ili-parovaya-shvabra | 5683884 | `previews/preview_12_*` |
| 15 | `13_vertikalnyj-pylesos-ili-obychnyj.html` | https://luxhomme.store/blog/vertikalnyj-pylesos-ili-obychnyj | 5683885 | `previews/preview_13_*` |
| 17 | `14_parovaya-shvabra-sborka-i-nasadki.html` | https://luxhomme.store/blog/parovaya-shvabra-sborka-i-nasadki | 5683886 | `previews/preview_14_*` |
| 19 | `15_programmy-aerogrilya.html` | https://luxhomme.store/blog/programmy-aerogrilya | 5683887 | `previews/preview_15_*` |

- Факты сверены 09.12 с таблицами характеристик и FAQ на карточках, сборка, режимы и насадки швабр и программы аэрогрилей ещё и с руководствами (PDF на карточках; у Dual Pro и Caffio PDF из картинок, прочитаны по страницам). Что именно сверено, в служебной таблице каждого файла.
- Гарантию в новых статьях не упоминаем: на карточках 3 года, в руководствах CoffeeMaker, SC-100 Max и Dual Pro базовая гарантия 1 год (открытый вопрос о гарантии).
- Статья 12 ссылается на 14: публиковать вместе.
- Сборка: `python3 -I wp/build_posts.py <11-15> [--draft]`. 36 внутренних ссылок на статьи и товары отдают 200 (09.12).
- Тексты карточек товаров в `wp/build_posts.py` поправлены 09.12: CoffeeMaker Classic (было «встроенный капучинатор, 4 режима», на карточке ручной капучинатор и 2 режима), SC-100 Max (было «подача пара меняется вместе с насадкой», на карточке 2 режима кнопкой), AirChef (убрано «без предварительного нагрева»: руководство советует разогрев), AirChef Dual Pro (убраны 30–220 °C и 8 часов: в руководстве 60–200 °C). Опубликованные статьи от этого не меняются; при снятии NEWYEAR20 01.01 (`remove_promo.py --apply`) в статьях 02, 04, 05, 07, 08, 10 обновятся и эти тексты карточек.
- Обложки: промпты `covers/PROMPTS_2026-12-09.md`, фото товаров для ChatGPT в архиве `luxhomme-covers-refs-0912.zip` (передан в чат 09.12, в репозиторий не кладём). Имена файлов и alt 11–15 прописаны в `wp/upload_covers.py`.
- Обложки получены 09.12, обрезка 1536×640 из 1536×1024 (сдвиг по высоте под технику) и увеличение до 2400×1000, JPG 231–397 КБ, медиатека 5683888–5683892 (`wp/covers.json`). Размыты искаженные надписи: «MILK» на молочнике Caffio (обложка 11), логотип на передней панели и на панели управления Dual Pro (обложка 15). Техника сверена с фото товаров на сайте. На ПК шапка режет верх экрана Caffio (11), ручки и площадки швабр (12), верх Dual Pro (15); на телефоне видно целиком.
- Опубликованы 09.12 по команде Ираклия (`wp/publish.py 11…15`). Проверено на витрине: код 200, title, H1, обложка, блок NEWYEAR20, canonical на себя, `index, follow`, все 5 в списке /blog. Статья 14 первые секунды после публикации отдавала шаблон главной (кэш витрины), через минуту открылась нормально.
- Переобход: 5 адресов добавлены в задачу виджету `seo/reindex-2026-12-08/widget-pereobhod-statej.md`. 01.01 снять NEWYEAR20 (`remove_promo.py` подхватит 11–15 сам).

## Расхождения, найденные 09.12 (уточнить у клиента)

- AirChef Dual Pro: на карточке 30–220 °C и таймер до 8 часов, в руководстве диапазон 60–200 °C.
- AirChef 5,5 л: в руководстве 12 программ с диапазоном 80–200 °C и 1–60 минут, для «Сухофруктов» 35–80 °C и до 480 минут, в описании 35–200 °C, в таблице 30–220 °C. В описании «готовит без предварительного нагрева», руководство советует разогрев 5–10 минут.
- CoffeeMaker Classic: на карточке объём порции 30–180 мл, в руководстве до 330 мл.
- Гарантия: на карточках 3 года, в руководствах CoffeeMaker Classic, SC-100 Max и AirChef Dual Pro базовая 1 год (у Dual Pro расширенная через бот лояльности).
- EcoSteam Pro: на карточке 25 минут без доливки, в руководстве пар заканчивается через 13–26 минут.
