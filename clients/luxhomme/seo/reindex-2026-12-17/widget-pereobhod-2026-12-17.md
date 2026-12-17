# Переобход 17.12: новые и обновлённые страницы (задания виджету)

Две задачи для Claude в Chrome: отдельно Яндекс Вебмастер и отдельно Google Search Console. Каждую вставлять в виджет целиком, в новом чате. Ответ виджета прислать в чат проекта.

Отправлять вручную нужно потому, что в `/sitemap.xml` статей блога нет: 17.12 там 33 адреса, статей 0 (задача разработчику, ТЗ v2, раздел 2).

**Новые статьи (опубликованы 16–17.12), 9 адресов:**

| № | Статья | Опубликована |
|---|---|---|
| 1 | /blog/chto-podarit-mame-na-novyj-god | 16.12 |
| 2 | /blog/novogodnee-menyu-v-aerogrile | 16.12 |
| 3 | /blog/samoochistka-i-sushka-moyushhego-pylesosa | 16.12 |
| 4 | /blog/moshhnaya-parovaya-shvabra | 16.12 |
| 5 | /blog/podarok-kofemanu-na-novyj-god | 17.12 |
| 6 | /blog/robot-dlya-mojki-okon | 17.12 |
| 7 | /blog/moshhnyj-vertikalnyj-pylesos | 17.12 |
| 8 | /blog/skolko-elektrichestva-tratit-aerogril | 17.12 |
| 9 | /blog/kak-pomyt-okna-zimoj | 17.12 |

**Обновлённые статьи (16.12 новое описание для сниппета), 6 адресов, отправлять после новых:** kak-razogrevat-edu-v-aerogrile, kakoy-obem-aerogrilya-vybrat, aerogril-odna-ili-dve-chashi, aerogril-bez-masla, kapsulnaya-kofemashina-dlya-doma, pylesos-dlya-laminata-i-plitki.

Все 15 адресов 17.12 отвечают 200, canonical на себя.

---

## Задача 1. Яндекс Вебмастер

```
Ты SEO-специалист. Задача: отправить новые и обновлённые страницы блога luxhomme.store на переобход в Яндекс Вебмастере и собрать их статус. Пиши по-русски, без длинных тире.

ПРАВИЛА
- Разрешено только одно действие: «Переобход страниц» (отправить адреса). Всё остальное только читаешь.
- Не меняй настройки сайта, регион, зеркала, права доступа, не удаляй страницы из поиска, не добавляй и не удаляй sitemap.
- Если появилась проверка «Я не робот», попроси пользователя пройти её вручную и продолжай.
- Если упираешься в дневной лимит переобхода, остановись и запиши, какие адреса не отправлены. Сначала отправляй группу А, потом группу Б.

ГРУППА А: новые статьи (отправить обязательно)
https://luxhomme.store/blog/chto-podarit-mame-na-novyj-god
https://luxhomme.store/blog/novogodnee-menyu-v-aerogrile
https://luxhomme.store/blog/samoochistka-i-sushka-moyushhego-pylesosa
https://luxhomme.store/blog/moshhnaya-parovaya-shvabra
https://luxhomme.store/blog/podarok-kofemanu-na-novyj-god
https://luxhomme.store/blog/robot-dlya-mojki-okon
https://luxhomme.store/blog/moshhnyj-vertikalnyj-pylesos
https://luxhomme.store/blog/skolko-elektrichestva-tratit-aerogril
https://luxhomme.store/blog/kak-pomyt-okna-zimoj

ГРУППА Б: обновлённое описание (отправить, если хватает лимита)
https://luxhomme.store/blog/kak-razogrevat-edu-v-aerogrile
https://luxhomme.store/blog/kakoy-obem-aerogrilya-vybrat
https://luxhomme.store/blog/aerogril-odna-ili-dve-chashi
https://luxhomme.store/blog/aerogril-bez-masla
https://luxhomme.store/blog/kapsulnaya-kofemashina-dlya-doma
https://luxhomme.store/blog/pylesos-dlya-laminata-i-plitki

ШАГИ
1. Открой webmaster.yandex.ru и выбери сайт https://luxhomme.store. Если сайтов несколько, проверь, что выбран именно этот.
2. «Индексирование» → «Переобход страниц». Запиши дневной лимит и сколько осталось.
3. Вставь адреса группы А, каждый с новой строки, и нажми «Отправить». Если лимита хватает, отправь группу Б тем же способом.
4. В таблице «Очередь» под формой запиши статус каждого отправленного адреса.
5. «Индексирование» → «Проверить статус URL»: проверь 3 адреса группы А (1, 5 и 9). Запиши: есть ли страница в поиске, дата последнего обхода, код ответа, который видел робот.
6. «Индексирование» → «Файлы Sitemap»: запиши, какие sitemap добавлены, дату последней загрузки и число адресов. Ничего не меняй.

ОТВЕТ (таблицами)
1. Лимит переобхода: до отправки и после.
2. Адрес | группа | отправлен (да/нет) | статус в очереди.
3. Проверка статуса 3 адресов: адрес | в поиске (да/нет) | дата обхода | код ответа.
4. Sitemap: адрес файла | дата загрузки | адресов.
5. Что не получилось и почему (лимит, ошибки, капча).
```

---

## Задача 2. Google Search Console

```
Ты SEO-специалист. Задача: запросить индексирование новых и обновлённых страниц блога luxhomme.store в Google Search Console и записать их статус. Пиши по-русски, без длинных тире.

ПРАВИЛА
- Разрешено только одно действие: «Запросить индексирование» в инструменте «Проверка URL». Всё остальное только читаешь.
- Не меняй настройки и пользователей, не удаляй страницы (раздел «Удаления» не открывай), не отправляй и не удаляй sitemap, не нажимай «Проверить исправление» (Validate fix).
- У Google дневная квота запросов индексирования, обычно около 10 адресов. Если появилось сообщение «Превышена квота», остановись и запиши, какие адреса не отправлены. Сначала группа А по порядку, потом группа Б.

ГРУППА А: новые статьи (по порядку)
1. https://luxhomme.store/blog/chto-podarit-mame-na-novyj-god
2. https://luxhomme.store/blog/novogodnee-menyu-v-aerogrile
3. https://luxhomme.store/blog/podarok-kofemanu-na-novyj-god
4. https://luxhomme.store/blog/samoochistka-i-sushka-moyushhego-pylesosa
5. https://luxhomme.store/blog/moshhnaya-parovaya-shvabra
6. https://luxhomme.store/blog/robot-dlya-mojki-okon
7. https://luxhomme.store/blog/kak-pomyt-okna-zimoj
8. https://luxhomme.store/blog/moshhnyj-vertikalnyj-pylesos
9. https://luxhomme.store/blog/skolko-elektrichestva-tratit-aerogril

ГРУППА Б: обновлённое описание (если осталась квота)
10. https://luxhomme.store/blog/kak-razogrevat-edu-v-aerogrile
11. https://luxhomme.store/blog/kakoy-obem-aerogrilya-vybrat
12. https://luxhomme.store/blog/aerogril-odna-ili-dve-chashi
13. https://luxhomme.store/blog/aerogril-bez-masla
14. https://luxhomme.store/blog/kapsulnaya-kofemashina-dlya-doma
15. https://luxhomme.store/blog/pylesos-dlya-laminata-i-plitki

ШАГИ
1. Открой search.google.com/search-console и выбери ресурс sc-domain:luxhomme.store (если его нет, ресурс https://luxhomme.store/).
2. Для каждого адреса по порядку:
   - вставь адрес в строку «Проверить URL» вверху страницы и нажми Enter;
   - дождись ответа и запиши статус: «URL есть в Google» или «URL нет в Google», и строку «Индексирование страницы» (например «Обнаружена, не проиндексирована»);
   - нажми «Запросить индексирование», дождись окна «Запрос отправлен» и запиши результат. Запрашивай для каждого адреса, даже если он уже «есть в Google»: у группы Б обновилось описание.
3. Если квота закончилась, допиши оставшиеся адреса в список «не отправлены».
4. Открой «Индексирование» → «Файлы Sitemap» и запиши, какие sitemap есть, статус, дату последнего чтения и число обнаруженных страниц. Ничего не меняй.

ОТВЕТ (таблицами)
1. Адрес | статус до запроса | запрос отправлен (да/нет/квота) | ошибка, если была.
2. Не отправлены из-за квоты: список адресов (их отправим завтра).
3. Sitemap: адрес файла | статус | дата чтения | страниц.
4. Что не получилось и почему.
```

---

## Дальше

- Если квота Google закончилась, оставшиеся адреса отправить на следующий день тем же промптом, только с ними.
- Через 5–7 дней проверить статус 9 новых статей в обоих кабинетах и показы по их запросам: «подарок маме на новый год», «новогоднее меню в аэрогриле», «подарок кофеману», «робот мойщик окон», «как помыть окна зимой», «мощная паровая швабра».
- Пока в sitemap нет статей, каждую новую публикацию отправлять так же вручную.
