# ТЗ разработчику витрины v2: технический SEO (16.12)

Заменяет открытые пункты ТЗ от 25.11 (`../tz-seo-razrabotchik-2026-11.md`). Все проверки по обходу 16.12 (`crawl.json`, `check_tests.json`). Приемка по каждому разделу.

## 1. Код 404 и страница 404

Несуществующие адреса отвечают 200 с title главной: `/xyz`, `/blog/xyz`, `/products/test-123`, `/catalog/xyz-123`, `/catalog/vibroplatformy`, `/my-account-2`, `/vi`, `/id`, `/contacts`, `/guarantee`, `/oplata`.
- **Динамические маршруты.** В них вызывать `notFound()`, если WordPress или WooCommerce не вернули запись. Клиентский загрузчик на таких адресах не показывать.
- **Страница 404.** Готовая: `../../ux/404-page-2026-12-16/` (`not-found.tsx`, CSS-модуль, README).
- **Приемка:** `curl -I` на адреса выше отвечает 404; на них новая страница с `noindex`.

## 2. Sitemap

Сейчас 33 адреса, статей 0, а в WordPress 83 опубликованные статьи.
- **Состав:** главная, каталог, 4 категории, все товары в наличии и не в наличии (без личных карточек виброплатформ), все статьи блога, служебные страницы. У каждого адреса `lastmod`. Новая статья попадает в файл сразу после публикации.
- **Приемка:** в `/sitemap.xml` 83+ адресов `/blog/`, все адреса отвечают 200, ни одного 404 или редиректа.

## 3. robots.txt

Добавить к текущему:
```
User-agent: *
Disallow: /*add-to-cart=
Disallow: /*?series=
Clean-param: utm_source&utm_medium&utm_campaign&utm_content&utm_term&yclid&yrclid&gclid&fbclid&from&_openstat
Sitemap: https://luxhomme.store/sitemap.xml
```
Приемка: строки на месте, Вебмастер («Анализ robots.txt») без ошибок.

## 4. Скорость ответа и вес страниц

24 страницы из 117 отвечают дольше 3 с, первый запрос к статье до 11 с, повторный около 0,3 с: страниц нет в кэше витрины.
- **Кэш:** включить кэш (ISR или revalidate) для статей и карточек, прогревать страницу после публикации или изменения в WordPress.
- **Главное изображение:** `priority` и размеры, lazy-load для галерей и отзывов.
- **Приемка:** первый ответ по адресам ниже не дольше 1,5 с.

Самые медленные 16.12 (секунды до первого байта):
- https://luxhomme.store/blog/vibroplatforma-s-ems-kak-rabotaet 10.97
- https://luxhomme.store/blog/vibroplatforma-ili-begovaya-dorozhka-chto-luchshe-dlya-domashnih-trenirovok 10.17
- https://luxhomme.store/blog/vibroplatforma-ufit-kak-vklyuchit-rezhimy-skorost-muzyka 10.01
- https://luxhomme.store/blog/vibroplatforma-dlya-pohudeniya 9.58
- https://luxhomme.store/blog/produkty-luxhomme-tehnika-dlya-uyuta-i-zaboty 6.08
- https://luxhomme.store/blog/programmy-aerogrilya 5.88
- https://luxhomme.store/products/salfetki-dlya-robota-mojshhika-okon-iz-mikrofibry-nabor-5-sht-uclean-max 5.51
- https://luxhomme.store/blog/poleznye-podarki-dlya-doma 5.23
- https://luxhomme.store/products/sc-100 5.19
- https://luxhomme.store/products/parovaya-shvabra-airsteam-pro-nasadka-dlya-pola-1-sht 5.11
- https://luxhomme.store/blog/uhod-za-kapsulnoy-kofemashinoy 4.97
- https://luxhomme.store/blog/vertikalnyj-moyushhij-i-kompaktnyj-pylesos-v-chyom-raznitsa-i-kak-vybrat 4.78
- https://luxhomme.store/products/parovaya-shvabra-airsteam-pro-rezervuar-dlya-parovoj-shvabry-1-sht 4.54
- https://luxhomme.store/products/kompaktnyj-moyushhij-pylesos-cleneo-pro 4.44
- https://luxhomme.store/blog/pylesos-dlya-laminata-i-plitki 4.39
- https://luxhomme.store/blog/ritualy-dlya-zhenshhin-kak-luxhomme-vdohnovlyae 4.28
- https://luxhomme.store/blog/trenirovka-na-vibroplatforme-15-minut 4.22
- https://luxhomme.store/blog/vertikalnyj-pylesos-ili-obychnyj 4.04
- https://luxhomme.store/blog/uborka-kuhni-parom 3.88
- https://luxhomme.store/products/smennye-tryapki-dlya-pola-3-sht-parovaya-shvabra-airsteam-pro 3.77
- https://luxhomme.store/blog/uhod-za-parovoy-shvabroy 3.76
- https://luxhomme.store/blog/vertikalnyy-pylesos-dlya-doma-s-zhivotnymi 3.73
- https://luxhomme.store/products/ecosteam-pro 3.42
- https://luxhomme.store/blog/plan-generalnoy-uborki-kvartiry 3.13

## 5. Старые адреса WordPress

`/product/*` → `/products/*` сейчас идет через 308. Для `/id`, `/vi`, `/my-account-2`, `/product-category/*`, `/author/*`, `/feed`, `/shop`, демо-товаров (`/products/white-wooden-chair`) отдавать 410 или 301 на ближайший раздел (полный список в ТЗ 25.11, задачи 3 и 24).

## 6. Главная

H1 на телефоне сейчас «Исполняйте желания». Нужен постоянный H1 с брендом и категорией, видимый на ПК и телефоне. Title и description из `../seo-teksty-2026-11.md`.

## 7. Разметка FAQ в статьях

Сейчас FAQPage строится только в 6 статьях, где вопросы собраны блоками `h2.wp-block-heading` «Частые вопросы» + `h3` + `p`.

В статьях с 07.12 вопросы оформлены так:
```html
<details><summary>Вопрос</summary><p>Ответ</p></details>
```
- **Что сделать:** строить FAQPage и из этих блоков (все `details > summary` и следующий за ним `p` в контенте статьи).
- **Приемка:** у статьи https://luxhomme.store/blog/aerogril-v-podarok в JSON-LD есть FAQPage с 4 вопросами, Яндекс Валидатор микроразметки без ошибок.

## 8. Разметка Product

Во всех 17 карточках нет brand. Добавить `brand: {"@type":"Brand","name":"Luxhommè"}`, `mpn` или `sku`, `offers.shippingDetails`, `hasMerchantReturnPolicy`. Рейтинг только по отзывам сайта.

## 9. Превью ссылок (og)

У 14 страниц нет og:image. Нужны og:image (фото товара, обложка статьи, для разделов баннер), og:type, og:url, og:site_name.
- https://luxhomme.store
- https://luxhomme.store/about
- https://luxhomme.store/buy
- https://luxhomme.store/catalog/aerogrili
- https://luxhomme.store/catalog/kofemashiny
- https://luxhomme.store/catalog/moyushchie-pylesosy
- https://luxhomme.store/catalog/parovye-shvabry
- https://luxhomme.store/contact
- https://luxhomme.store/cookie
- https://luxhomme.store/delivery
- https://luxhomme.store/offer
- https://luxhomme.store/privacy
- https://luxhomme.store/returns
- https://luxhomme.store/service

## 10. Title с двойным брендом

Убрать повтор «| Luxhommè | Luxhommè»:
- https://luxhomme.store/about
- https://luxhomme.store/buy
- https://luxhomme.store/contact
- https://luxhomme.store/cookie
- https://luxhomme.store/delivery
- https://luxhomme.store/offer
- https://luxhomme.store/privacy
- https://luxhomme.store/returns
- https://luxhomme.store/service

## 11. Перелинковка

Блок «Статьи по теме» на карточках и в категориях: статьи, где есть ссылка на этот товар (из контента WordPress). «Товары из статьи» подбирать по ссылкам в тексте, без аксессуаров.

## 12. Категории «бренд + тип»

Страниц `/catalog/vibroplatformy`, `/catalog/roboty-mojshhiki-okon`, вертикальных пылесосов нет (адреса отдают главную). Создать как остальные 4 категории: в меню, sitemap, хлебных крошках.

## 13. llms.txt

Разместить `../llms.txt` по адресу `/llms.txt` как `text/plain`. Сейчас по адресу отдается главная.

## 14. Мелкое

- **Мета-теги статей** брать из `yoast_head_json`.
- **Alt фото галереи товаров** брать из медиатеки WordPress. Проверка 22.12: на /products/kompaktnyj-moyushhij-pylesos-cleneo-pro у главного фото и слайдов alt «Название — фото N», у 26 миниатюр галереи (sizes="64px") `alt=""`; alt в медиатеке заполнены. Обложки в блоке связанных статей на /blog/* тоже выводятся с `alt=""`: брать alt из `featured_media`. Иконки (звёзды, соцсети, стрелки) с пустым alt оставить: они декоративные.
- **Битые ссылки** `/comments/feed`, `/my-account/` убрать.
- **www.luxhomme.store:** проверить 301 на основной домен, из нашего окружения адрес недоступен.


## Дополнение 16.12: PDF в выдаче

По запросу «виброплатформа с пультом» Яндекс показывает инструкцию `/wp-content/uploads/2025/11/Rukovodstvo_polzovatelya_Vibroplatforma_2D.pdf` вместо карточки /products/ufit-2d. Отдавать для PDF в `/wp-content/uploads/` заголовок `X-Robots-Tag: noindex`. Приемка: `curl -sI <адрес PDF>` показывает этот заголовок.

## Дополнение 17.12: меню ведёт на снятые виброплатформы

В меню сайта (раздел «Забота») пункты «uFit 2D Pro с EMS» → /products/ufit-2d-ems и виброплатформа 3D → /products/vibroplatforma-dlya-pohudeniya-3d-c-ems-tokami-i-nagrevom-do-150-kg. Обе страницы отвечают 404, товаров нет в каталоге. Убрать эти пункты из меню (или вернуть товары в каталог, если их снимали временно). Приемка: на главной нет ссылок на эти адреса.
