# Индексация luxhomme.store: Яндекс Вебмастер и Google Search Console (09.12.2026)

Задача: отправить на обход новые статьи блога и коммерческие страницы, затем снять состояние индекса сайта в целом. Файл заменяет `seo/reindex-2026-12-08/widget-pereobhod-statej.md`: там 16 статей, здесь все новые статьи, каталог, категории и товары.

Как запускать: в Chrome с Claude под аккаунтом, у которого есть доступ к luxhomme.store в Яндекс Вебмастере и к ресурсу `sc-domain:luxhomme.store` в Search Console. Скопировать блок «Промпт» целиком, ответ прислать в чат. Можно пройти и вручную по тем же шагам.

## Что проверено 09.12 отсюда

- 109 адресов сайта (главная, 9 служебных страниц, каталог и 4 категории, /blog, 17 видимых товаров, 76 статей): у всех код 200, canonical на себя, `index, follow`.
- В `/sitemap.xml` 16 адресов: главная, служебные страницы, /blog, /catalog и 4 категории. Товаров 0, статей 0. Роботы находят статьи и товары только по ссылкам, поэтому переобход нужен вручную, пока sitemap не исправят.
- Две карточки из каталога отдают заглушку «Товар» с `noindex`: uFit 2D Pro с EMS (`/products/ufit-2d-ems`) и виброплатформа 3D с EMS и нагревом (`/products/vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg`). В WooCommerce обе в статусе «Личное», нет в наличии. На них ведут ссылки из меню каталога на каждой странице сайта и из текста 6 статей (список в конце файла). В список на обход не включены.
- 09.12 примерно с 11:05 до 11:09 МСК витрина отдавала 503 и 502. Если роботы попали в это окно, в статистике обхода будут ошибки 5xx за 09.12.

## Промпт

```
Ты SEO-специалист. Задача: отправить страницы luxhomme.store на переобход в Яндекс Вебмастере и запросить индексирование в Google Search Console, затем снять состояние индекса сайта. Пиши по-русски, без длинных тире.

ПРАВИЛА
- Разрешены только два действия: «Переобход страниц» в Вебмастере и «Запросить индексирование» в Search Console. Всё остальное только читаешь.
- Не меняй настройки, регион, зеркала, права пользователей, важные страницы. Не удаляй страницы из поиска, не отправляй и не удаляй файлы sitemap, не нажимай «Проверить исправление» (Validate fix).
- Если упираешься в дневной лимит, остановись на этом шаге и запиши, какие адреса не отправлены.
- Если интерфейс отличается от описания, выбирай ближайший вариант и запиши, что выбрал.

СПИСОК A. НОВЫЕ СТАТЬИ БЛОГА (от новых к старым)
1. https://luxhomme.store/blog/programmy-aerogrilya
2. https://luxhomme.store/blog/parovaya-shvabra-sborka-i-nasadki
3. https://luxhomme.store/blog/vertikalnyj-pylesos-ili-obychnyj
4. https://luxhomme.store/blog/paroochistitel-ili-parovaya-shvabra
5. https://luxhomme.store/blog/kofemashina-dlya-ofisa
6. https://luxhomme.store/blog/vibroplatforma-ufit-kak-vklyuchit-rezhimy-skorost-muzyka
7. https://luxhomme.store/blog/cena-aerogrilya
8. https://luxhomme.store/blog/besprovodnoj-moyushhij-pylesos-plyusy-i-minusy
9. https://luxhomme.store/blog/chto-podarit-zhene-na-novyj-god
10. https://luxhomme.store/blog/cena-kofemashiny-dlya-doma
11. https://luxhomme.store/blog/kak-myt-poly-moyushhim-pylesosom
12. https://luxhomme.store/blog/chto-takoe-aerogril
13. https://luxhomme.store/blog/kofemashina-dlya-kapsul-nespresso-dolce-gusto-chald
14. https://luxhomme.store/blog/vibroplatforma-dlya-pohudeniya
15. https://luxhomme.store/blog/parovaya-shvabra-polza-i-vred
16. https://luxhomme.store/blog/besprovodnoj-vertikalnyj-pylesos-kak-vybrat-po-bataree
17. https://luxhomme.store/blog/novye-kofemashiny-luxhomme
18. https://luxhomme.store/blog/chto-podarit-na-novyj-god-tehnika-dlya-doma
19. https://luxhomme.store/blog/podarok-mame-po-byudzhetu
20. https://luxhomme.store/blog/chto-podarit-mame-na-den-materi

СПИСОК B. КОММЕРЧЕСКИЕ СТРАНИЦЫ
21. https://luxhomme.store
22. https://luxhomme.store/catalog
23. https://luxhomme.store/catalog/kofemashiny
24. https://luxhomme.store/catalog/aerogrili
25. https://luxhomme.store/catalog/parovye-shvabry
26. https://luxhomme.store/catalog/moyushchie-pylesosy
27. https://luxhomme.store/blog
28. https://luxhomme.store/products/caffio-professional
29. https://luxhomme.store/products/airgrill-dual-pro
30. https://luxhomme.store/products/airgrill
31. https://luxhomme.store/products/coffee
32. https://luxhomme.store/products/sc-100
33. https://luxhomme.store/products/ecosteam-pro
34. https://luxhomme.store/products/vertikalnyj-suhoj-pylesos-aerlyn
35. https://luxhomme.store/products/vertikalnyj-moyushhij-pylesos-aqvion-pro
36. https://luxhomme.store/products/kompaktnyj-moyushhij-pylesos-cleneo-pro
37. https://luxhomme.store/products/window
38. https://luxhomme.store/products/ufit-2d
39. https://luxhomme.store/products/cremax (нет в наличии)
40. https://luxhomme.store/products/steamly-pro (нет в наличии)
41. https://luxhomme.store/products/parovaya-shvabra-airsteam-pro-rezervuar-dlya-parovoj-shvabry-1-sht
42. https://luxhomme.store/products/parovaya-shvabra-airsteam-pro-nasadka-dlya-pola-1-sht
43. https://luxhomme.store/products/smennye-tryapki-dlya-pola-3-sht-parovaya-shvabra-airsteam-pro (нет в наличии)
44. https://luxhomme.store/products/salfetki-dlya-robota-mojshhika-okon-iz-mikrofibry-nabor-5-sht-uclean-max

СПИСОК C. СТАРЫЕ СТАТЬИ (только для Вебмастера и только если после A и B остался лимит)
45. https://luxhomme.store/blog/vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat
46. https://luxhomme.store/blog/kakaya-bytovaya-tehnika-dejstvitelno-ekonomit-vremya-doma
47. https://luxhomme.store/blog/vibroplatforma-ili-begovaya-dorozhka-chto-luchshe-dlya-domashnih-trenirovok
48. https://luxhomme.store/blog/kak-pravilno-zanimatsya-na-vibroplatforme-novichku-uprazhneniya-i-rekomendatsii
49. https://luxhomme.store/blog/kak-vybrat-kofemashinu-dlya-malenkoj-kuhni
50. https://luxhomme.store/blog/chto-mozhno-gotovit-v-aerogrile-kazhdyj-den-idei-dlya-zavtraka-obeda-i-uzhina
51. https://luxhomme.store/blog/aerogril-kakogo-obyoma-vybrat-dlya-semi-iz-2-3-ili-4-chelovek
52. https://luxhomme.store/blog/moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat
53. https://luxhomme.store/blog/kak-vybrat-parovuyu-shvabru-dlya-kvartiry-i-chastnogo-doma
54. https://luxhomme.store/blog/kakuyu-kofemashinu-vybrat-dlya-kapuchino-i-latte-doma
55. https://luxhomme.store/blog/mozhno-li-myt-laminat-parovoj-shvabroj-i-kak-delat-eto-pravilno
56. https://luxhomme.store/blog/kakoj-pylesos-luchshe-vybrat-dlya-doma-s-zhivotnymi
57. https://luxhomme.store/blog/aerogril-ili-duhovka-chto-luchshe-vybrat-dlya-doma
58. https://luxhomme.store/blog/kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma
59. https://luxhomme.store/blog/kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry
60. https://luxhomme.store/blog/parovaya-shvabra-ili-moyushhij-pylesos-chto-luchshe-vybrat-dlya-doma
61. https://luxhomme.store/blog/kakuyu-bytovuyu-tehniku-dlya-doma-sovetuyut-eksperty
62. https://luxhomme.store/blog/luchshie-parovye-shvabry-dlya-doma-rejting-modelej-luxhomm
63. https://luxhomme.store/blog/kakuyu-kofemashinu-vybrat-dlya-doma-sovety-i-rekomendatsii
64. https://luxhomme.store/blog/moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat
65. https://luxhomme.store/blog/luchshie-vertikalnye-pylesosy-dlya-doma-kak-vybrat-podhodyashhuyu-model
66. https://luxhomme.store/blog/kofemashina-4-v-1
67. https://luxhomme.store/blog/kak-prigotovit-kapuchino-doma
68. https://luxhomme.store/blog/espresso-lungo-americano-otlichiya
69. https://luxhomme.store/blog/uhod-za-kapsulnoy-kofemashinoy
70. https://luxhomme.store/blog/kofemashina-dlya-malenkoy-kuhni
71. https://luxhomme.store/blog/parovaya-shvabra-chto-mozhno-chistit
72. https://luxhomme.store/blog/uborka-kuhni-parom
73. https://luxhomme.store/blog/plan-generalnoy-uborki-kvartiry
74. https://luxhomme.store/blog/vertikalnyy-pylesos-dlya-doma-s-zhivotnymi
75. https://luxhomme.store/blog/pylesos-dlya-laminata-i-plitki
76. https://luxhomme.store/blog/ochistka-mezhplitochnyh-shvov-parom
77. https://luxhomme.store/blog/uhod-za-parovoy-shvabroy
78. https://luxhomme.store/blog/kak-vybrat-vibroplatformu-dlya-doma
79. https://luxhomme.store/blog/pervye-trenirovki-na-vibroplatforme-doma
80. https://luxhomme.store/blog/2d-ili-3d-vibroplatforma-raznica
81. https://luxhomme.store/blog/vibroplatforma-s-ems-kak-rabotaet
82. https://luxhomme.store/blog/trenirovka-na-vibroplatforme-15-minut
83. https://luxhomme.store/blog/kapsulnaya-kofemashina-dlya-doma
84. https://luxhomme.store/blog/kak-razogrevat-edu-v-aerogrile
85. https://luxhomme.store/blog/kak-uhazhivat-za-aerogrilem
86. https://luxhomme.store/blog/kakoy-obem-aerogrilya-vybrat
87. https://luxhomme.store/blog/aerogril-bez-masla
88. https://luxhomme.store/blog/aerogril-ili-multivarka
89. https://luxhomme.store/blog/aerogril-ili-duhovka
90. https://luxhomme.store/blog/chto-prigotovit-v-aerogrile
91. https://luxhomme.store/blog/kakoy-vertikalnyy-pylesos-vybrat
92. https://luxhomme.store/blog/kak-vybrat-parovuyu-shvabru
93. https://luxhomme.store/blog/parovaya-shvabra-ili-moyushchiy-pylesos
94. https://luxhomme.store/blog/aerogril-odna-ili-dve-chashi
95. https://luxhomme.store/blog/kak-vybrat-aerogril-dlya-doma
96. https://luxhomme.store/blog/novinki-luxhomm-kotorye-zabotyatsya-o-vas-i-vashem-dome
97. https://luxhomme.store/blog/filosofiya-uyuta-kak-luxhomme-pomogaet-zabot
98. https://luxhomme.store/blog/ritualy-dlya-zhenshhin-kak-luxhomme-vdohnovlyae
99. https://luxhomme.store/blog/produkty-luxhomme-tehnika-dlya-uyuta-i-zaboty
100. https://luxhomme.store/blog/luxhomme-tehnika-dlya-doma-kotoraya-osvobozhd

ШАГ 1. ЯНДЕКС ВЕБМАСТЕР: ПЕРЕОБХОД
1. Открой webmaster.yandex.ru, сайт https://luxhomme.store, «Индексирование» → «Переобход страниц».
2. Запиши дневной лимит и сколько осталось.
3. Посмотри очередь: адреса из списков, которые уже стоят в очереди или обработаны сегодня, повторно не отправляй.
4. Вставь адреса списком по одному на строку в порядке A, B, затем C, сколько позволяет лимит, и отправь.
5. Запиши статус каждого отправленного адреса в очереди и номер первого адреса, который не поместился.

ШАГ 2. ЯНДЕКС ВЕБМАСТЕР: СОСТОЯНИЕ САЙТА (только чтение)
1. «Индексирование» → «Страницы в поиске»: сколько страниц в поиске сейчас, сколько добавлено и исключено за последние 2 недели. Отдельно число страниц с /blog/ и с /products/ в поиске (фильтр по URL, если есть). Причины исключения с количеством и 2–3 примерами адресов на каждую причину.
2. «Индексирование» → «Проверить статус URL» для адресов №5, №16 (статьи), №28 (товар), №23 (категория): дата последнего обхода, в поиске или нет, причина.
3. «Индексирование» → «Файлы Sitemap»: какие файлы, дата последней загрузки роботом, сколько адресов, ошибки. Ничего не отправляй.
4. «Индексирование» → «Статистика обхода»: сколько страниц обойдено за неделю, есть ли ответы 5xx и 4xx, за какие даты, 3–5 примеров адресов с ошибками.
5. «Диагностика» → «Диагностика сайта»: все проблемы (фатальные, критичные, возможные) с текстом и датой.

ШАГ 3. GOOGLE SEARCH CONSOLE: ЗАПРОС ИНДЕКСИРОВАНИЯ
1. Открой search.google.com/search-console, ресурс sc-domain:luxhomme.store.
2. Иди по адресам списков A и B по порядку. Для каждого вставь адрес в строку «Проверка URL» и запиши статус («URL есть в Google» или «URL нет в Google», дата последнего сканирования, канонический адрес по версии Google).
3. Если «URL есть в Google», запрос не отправляй, переходи к следующему. Если «URL нет в Google», нажми «Запросить индексирование» и запиши результат.
4. Не больше 10 запросов индексирования за день. После 10-го запроса или ошибки квоты дальше только проверяй статус без запроса, до конца списков A и B, если хватает времени. Запиши номер первого адреса, по которому запрос не отправлен.

ШАГ 4. GOOGLE SEARCH CONSOLE: СОСТОЯНИЕ САЙТА (только чтение)
1. «Индексирование» → «Страницы»: сколько страниц проиндексировано и сколько нет, дата обновления отчета. Причины «Почему страницы не индексируются» с количеством и 2–3 примерами на каждую, особенно для адресов с /blog/ и /products/.
2. «Индексирование» → «Файлы Sitemap»: статус /sitemap.xml, дата последнего чтения, сколько обнаружено адресов. Ничего не отправляй.
3. «Настройки» → «Статистика сканирования»: всего запросов сканирования за 90 дней, среднее время ответа, статус хоста (robots.txt, DNS, подключение к серверу), доля ответов 5xx и даты.

ОТВЕТ
1. Вебмастер, переобход: адрес | отправлен (да/нет) | статус в очереди. Лимит до и после, номер первого неотправленного адреса.
2. Вебмастер, состояние: страниц в поиске, добавлено и исключено за 2 недели, /blog/ и /products/ в поиске, причины исключения с примерами, статус 4 проверенных адресов, sitemap, статистика обхода (5xx, 4xx), диагностика.
3. Search Console, по каждому проверенному адресу: адрес | статус | дата сканирования | канонический адрес Google | запрос отправлен (да/нет/ошибка).
4. Search Console, состояние: проиндексировано и не проиндексировано, причины с примерами, sitemap, статистика сканирования.
5. Что не получилось и почему. Какие номера адресов отправить завтра в Вебмастере и в Search Console.
```

## Порядок на следующие дни

- Search Console: до 10 запросов в день. При условии, что ни одной из новых статей еще нет в Google: 09.12 статьи №1–10, 10.12 №11–20, 11.12 со №21 (главная, каталог, категории, товары) только для тех, которых нет в Google. Тот же промпт, в ответе виджет назовет номер, с которого продолжать.
- Вебмастер: остаток списков тем же промптом на следующий день. Новые статьи отправлять в день публикации, пока их нет в sitemap.
- Через 5–7 дней проверить статус URL новых статей и показы по ним в Вебмастере и Search Console.

## Разработчику (не для виджета)

1. Sitemap: добавить в `/sitemap.xml` все статьи блога и видимые товары с реальной датой изменения (п. 2 ТЗ от 25.11). Ожидаемый состав на 09.12: 16 текущих адресов, 17 товаров, 76 статей, всего 109. Скрытые и личные товары (подарочные сертификаты, uFit 2D Pro с EMS, виброплатформа 3D, uFit 3D Max) в sitemap не включать. После выкладки перечитать sitemap в Вебмастере и Search Console.
2. Меню каталога на каждой странице и /catalog ссылаются на две личные карточки (uFit 2D Pro с EMS и виброплатформа 3D с EMS и нагревом), они открываются заглушкой «Товар» с `noindex`. Убрать их из меню и каталога, пока товары скрыты, или вернуть карточкам статус «Опубликовано».
3. Несуществующие адреса отдают 200 вместо 404 (например `/sitemap_index.xml`, `/wp-sitemap.xml`). Нужен код 404, иначе роботы индексируют пустые страницы.
4. По желанию: отправка новых и измененных адресов через IndexNow при публикации в WordPress (Яндекс и Bing принимают IndexNow). Нужен ключ в файле в корне сайта.
5. Падение витрины 09.12 около 11:05–11:09 МСК: проверить логи процесса витрины.

## По контенту (решение за Ираклием)

В тексте 6 статей есть ссылки на скрытые карточки uFit 2D Pro с EMS и виброплатформы 3D (сверх ссылок из меню):

- /blog/vibroplatforma-ufit-kak-vklyuchit-rezhimy-skorost-muzyka (вся статья про 3D)
- /blog/vibroplatforma-dlya-pohudeniya
- /blog/chto-podarit-zhene-na-novyj-god
- /blog/chto-podarit-na-novyj-god-tehnika-dlya-doma
- /blog/podarok-mame-po-byudzhetu
- /blog/chto-podarit-mame-na-den-materi

Сначала узнать у клиента, вернутся ли товары в продажу до Нового года. Если нет: заменить ссылки и карточки на uFit 2D Standard (в наличии) или убрать их. Статью про 3D оставить как инструкцию для владельцев, ссылку на товар убрать.
