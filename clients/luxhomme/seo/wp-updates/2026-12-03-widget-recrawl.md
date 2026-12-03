# Промпт для Claude в Chrome: переобход в Вебмастере, индексирование в Search Console, тестовый сертификат (03.12.2026)

Зачем: статей блога нет в sitemap (задача 2 ТЗ разработчику), 03.12 у 25 статей сокращены заголовки. Пока разработчик не добавил блог в sitemap, отправляем страницы роботам вручную. Статьи-дубли (8 штук, будут склеены 301) не отправляем.

Запускать в Chrome под аккаунтом с доступом к Яндекс Вебмастеру, Google Search Console (ресурс sc-domain:luxhomme.store) и админке WordPress luxhomme.store. Ответ виджета прислать в чат.

```
Ты помощник SEO-специалиста. Сделай три задачи для сайта https://luxhomme.store. Больше ничего не меняй: настройки, регион, sitemap, другие страницы и товары не трогай. Пиши по-русски, без длинных тире.

ЗАДАЧА 1. ЯНДЕКС ВЕБМАСТЕР: ПЕРЕОБХОД
Открой webmaster.yandex.ru, сайт https://luxhomme.store, раздел «Индексирование» → «Переобход страниц». Посмотри дневной лимит. Отправь на переобход адреса из списка ниже по порядку, сколько позволяет лимит (по одному адресу на строку, можно пакетом). Если лимит меньше списка, отправь первые по порядку и запиши, с какого адреса продолжить завтра.

СПИСОК (57 адресов):
https://luxhomme.store/
https://luxhomme.store/catalog
https://luxhomme.store/catalog/kofemashiny
https://luxhomme.store/catalog/aerogrili
https://luxhomme.store/catalog/parovye-shvabry
https://luxhomme.store/catalog/moyushchie-pylesosy
https://luxhomme.store/blog/chto-podarit-na-novyj-god-tehnika-dlya-doma
https://luxhomme.store/blog/podarok-mame-po-byudzhetu
https://luxhomme.store/blog/chto-podarit-mame-na-den-materi
https://luxhomme.store/blog/vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat
https://luxhomme.store/blog/kakaya-bytovaya-tehnika-dejstvitelno-ekonomit-vremya-doma
https://luxhomme.store/blog/vibroplatforma-ili-begovaya-dorozhka-chto-luchshe-dlya-domashnih-trenirovok
https://luxhomme.store/blog/kak-pravilno-zanimatsya-na-vibroplatforme-novichku-uprazhneniya-i-rekomendatsii
https://luxhomme.store/blog/kak-vybrat-kofemashinu-dlya-malenkoj-kuhni
https://luxhomme.store/blog/chto-mozhno-gotovit-v-aerogrile-kazhdyj-den-idei-dlya-zavtraka-obeda-i-uzhina
https://luxhomme.store/blog/aerogril-kakogo-obyoma-vybrat-dlya-semi-iz-2-3-ili-4-chelovek
https://luxhomme.store/blog/moyushhij-ili-obychnyj-vertikalnyj-pylesos-chto-luchshe-vybrat
https://luxhomme.store/blog/kak-vybrat-parovuyu-shvabru-dlya-kvartiry-i-chastnogo-doma
https://luxhomme.store/blog/kakuyu-kofemashinu-vybrat-dlya-kapuchino-i-latte-doma
https://luxhomme.store/blog/mozhno-li-myt-laminat-parovoj-shvabroj-i-kak-delat-eto-pravilno
https://luxhomme.store/blog/kakoj-pylesos-luchshe-vybrat-dlya-doma-s-zhivotnymi
https://luxhomme.store/blog/aerogril-ili-duhovka-chto-luchshe-vybrat-dlya-doma
https://luxhomme.store/blog/kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma
https://luxhomme.store/blog/kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry
https://luxhomme.store/blog/parovaya-shvabra-ili-moyushhij-pylesos-chto-luchshe-vybrat-dlya-doma
https://luxhomme.store/blog/kakuyu-bytovuyu-tehniku-dlya-doma-sovetuyut-eksperty
https://luxhomme.store/blog/luchshie-parovye-shvabry-dlya-doma-rejting-modelej-luxhomm
https://luxhomme.store/blog/kakuyu-kofemashinu-vybrat-dlya-doma-sovety-i-rekomendatsii
https://luxhomme.store/blog/moyushhie-pylesosy-dlya-mebeli-kak-vybrat-i-pravilno-ispolzovat
https://luxhomme.store/blog/luchshie-vertikalnye-pylesosy-dlya-doma-kak-vybrat-podhodyashhuyu-model
https://luxhomme.store/blog/kofemashina-4-v-1
https://luxhomme.store/blog/kak-prigotovit-kapuchino-doma
https://luxhomme.store/blog/espresso-lungo-americano-otlichiya
https://luxhomme.store/blog/uhod-za-kapsulnoy-kofemashinoy
https://luxhomme.store/blog/parovaya-shvabra-chto-mozhno-chistit
https://luxhomme.store/blog/uborka-kuhni-parom
https://luxhomme.store/blog/plan-generalnoy-uborki-kvartiry
https://luxhomme.store/blog/pylesos-dlya-laminata-i-plitki
https://luxhomme.store/blog/ochistka-mezhplitochnyh-shvov-parom
https://luxhomme.store/blog/uhod-za-parovoy-shvabroy
https://luxhomme.store/blog/kak-vybrat-vibroplatformu-dlya-doma
https://luxhomme.store/blog/pervye-trenirovki-na-vibroplatforme-doma
https://luxhomme.store/blog/2d-ili-3d-vibroplatforma-raznica
https://luxhomme.store/blog/vibroplatforma-s-ems-kak-rabotaet
https://luxhomme.store/blog/trenirovka-na-vibroplatforme-15-minut
https://luxhomme.store/blog/kapsulnaya-kofemashina-dlya-doma
https://luxhomme.store/blog/kak-razogrevat-edu-v-aerogrile
https://luxhomme.store/blog/kak-uhazhivat-za-aerogrilem
https://luxhomme.store/blog/aerogril-bez-masla
https://luxhomme.store/blog/aerogril-ili-multivarka
https://luxhomme.store/blog/aerogril-odna-ili-dve-chashi
https://luxhomme.store/blog/kak-vybrat-aerogril-dlya-doma
https://luxhomme.store/blog/novinki-luxhomm-kotorye-zabotyatsya-o-vas-i-vashem-dome
https://luxhomme.store/blog/filosofiya-uyuta-kak-luxhomme-pomogaet-zabot
https://luxhomme.store/blog/ritualy-dlya-zhenshhin-kak-luxhomme-vdohnovlyae
https://luxhomme.store/blog/produkty-luxhomme-tehnika-dlya-uyuta-i-zaboty
https://luxhomme.store/blog/luxhomme-tehnika-dlya-doma-kotoraya-osvobozhd

ЗАДАЧА 2. GOOGLE SEARCH CONSOLE: ЗАПРОС ИНДЕКСИРОВАНИЯ
Открой search.google.com/search-console, ресурс sc-domain:luxhomme.store. Для каждого адреса ниже: вставь адрес в строку «Проверка URL» вверху, дождись результата, запиши статус («URL есть в Google» или «URL нет в Google» и причину), затем нажми «Запросить индексирование». Если Google пишет, что лимит запросов исчерпан, остановись и запиши, на каком адресе.
https://luxhomme.store/blog/chto-podarit-na-novyj-god-tehnika-dlya-doma
https://luxhomme.store/blog/podarok-mame-po-byudzhetu
https://luxhomme.store/blog/chto-podarit-mame-na-den-materi
https://luxhomme.store/blog/kak-vybrat-parovuyu-shvabru-dlya-kvartiry-i-chastnogo-doma
https://luxhomme.store/blog/aerogril-ili-duhovka-chto-luchshe-vybrat-dlya-doma
https://luxhomme.store/blog/kapsulnaya-ili-zernovaya-kofemashina-chto-luchshe-dlya-doma
https://luxhomme.store/blog/kakoj-vertikalnyj-pylesos-vybrat-dlya-kvartiry
https://luxhomme.store/blog/vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat
https://luxhomme.store/blog/kak-vybrat-vibroplatformu-dlya-doma
https://luxhomme.store/blog/aerogril-kakogo-obyoma-vybrat-dlya-semi-iz-2-3-ili-4-chelovek

ЗАДАЧА 3. WORDPRESS: ТЕСТОВЫЙ ПОДАРОЧНЫЙ СЕРТИФИКАТ
Открой https://luxhomme.store/wp-admin/edit.php?post_type=product, найди товар «Подарочный сертификат 1 ₽» (адрес podarochnyj-sertifikat-1). Открой «Быстрое редактирование» и поставь статус «Черновик», нажми «Обновить». Не удаляй и не меняй другие поля и другие сертификаты (на 5 000–30 000 ₽ не трогать). Если у товара есть заказы или он нужен для чего-то (видно в описании или заметках), ничего не меняй и напиши об этом.

ОТЧЁТ
1. Вебмастер: лимит переобхода, сколько адресов отправлено, с какого продолжить, ошибки.
2. Search Console: таблица «адрес, статус до запроса, запрос отправлен да/нет».
3. Сертификат: статус до и после.
```
