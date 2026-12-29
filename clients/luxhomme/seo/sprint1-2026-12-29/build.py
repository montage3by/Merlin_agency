"""Отчёт по первому спринту SEO (задача Битрикс24 39999, 15 задач, срок 25.12), статусы на 29.12. HTML -> PDF через Playwright."""
T = [
 ("1","Страница 404","done","Макет и компонент 16.12, приёмка 22.12","—","/xyz, /blog/xyz, /products/xyz отдают 404"),
 ("2","Убрать «премиальная»","no","Тексты замены готовы 22.12","Заменить в 3 местах кода: layout.tsx, page.tsx, manifest.ts","На главной 6 раз, в manifest 1"),
 ("3","Статьи блога в sitemap","no","Каждая партия статей уходит на ручной переобход (6 заданий в декабре)","Починить sitemap.ts, lastmod, IndexNow","39 адресов (добавлены новинки), статей 0 из 97"),
 ("4","llms.txt","no","Файл готов, обновлён 22.12","Положить в public","/llms.txt отдаёт 404"),
 ("5","Скорость главной","part","Баннеры: нужны исходники","Вёрстка, CSS, JS, размеры картинок","Ответ главной 1,2–1,4 с. PSI 22.12: 75, LCP 4,7 с; 29.12 не замерено (лимит API)"),
 ("6","Ответ сервера, кэш","part","24 битые ссылки в статьях исправлены 17.12","ISR, мониторинг, og:image, логи 503","/blog 4,5–6,7 с (5 замеров); og:image Dual Pro отдаёт 500"),
 ("7","Старые домены","chk","Приёмка","Сертификаты и 301 для www, .ru, sale","Из нашей среды не проверить, нужна проверка с компьютера"),
 ("8","Мета-теги и H1","part","Описания 51 статьи, короткие title 25 статей, 6 описаний с низким CTR, тексты главной и карточек","Бренд один раз в title, один H1 на главной, шаблон карточек","Двойной бренд: главная, О нас, Контакты, Доставка, Возврат и др.; на главной 3 H1"),
 ("9","Alt у картинок","part","Наша часть сделана: 58 файлов и 8 картинок в статьях (22.12), 24 у CremaX (11.12), 122 файла (26.11)","Галерея товара и связанные статьи выводят alt=\"\"","Dual Pro: 67 из 83 картинок на странице без alt (миниатюры, слайды, иконки)"),
 ("10","Разметка schema.org","no","Данные для разметки собраны","Product: brand, доставка, возврат; FAQPage; Article author; Organization","Brand в Product нет; FAQPage в новых статьях и на Dual Pro нет"),
 ("15","Метрика и цели","part","Цели корзина, заказ создан, заказ оплачен работают с конца ноября","События: 1 клик, звонок, подписка, колесо фортуны","Привязку Метрики к Вебмастеру проверить в кабинете"),
 ("18","Дубли с метками","part","Строка Clean-param готова","Добавить в robots.txt, выгрузить список копий","В robots.txt есть Sitemap и Host, Clean-param нет"),
 ("22","Инструкции","part","HTML-инструкции uFit (08.12) и сборка паровых швабр (09.12)","Заголовки PDF, noindex для PDF, страницы инструкций","Без изменений с 22.12"),
 ("23","Сервисы Яндекса","chk","Нужен вход в Яндекс Бизнес и Вебмастер","YML-фид по адресу","Не проверено"),
 ("24","Аэрогриль с двумя чашами","part","Title, description, H1 готовы 16.12, статья про две чаши есть","Применить тексты (товары нам закрыты), разметка FAQ, ссылка на статью","Title «Купить аэрогриль … (2 чаши) — 15 790 ₽», без «с двумя чашами»; FAQPage нет"),
]
L = {"done": ("Сделано", "#6B743F", "#FFFFFF"), "part": ("Частично", "#DDD7C1", "#2A2A2A"), "no": ("Не сделано", "#B5533C", "#FFFFFF"), "chk": ("Не проверено", "#9A968B", "#FFFFFF")}
cnt = {k: sum(1 for t in T if t[2] == k) for k in L}
rows = "".join(f"<tr><td class=n>{n}</td><td><b>{name}</b></td><td><span class=b style='background:{L[s][1]};color:{L[s][2]}'>{L[s][0]}</span></td><td>{us}</td><td>{it}</td><td>{chk}</td></tr>" for n, name, s, us, it, chk in T)
html = f"""<!doctype html><html lang=ru><head><meta charset=utf-8><style>
@page {{ size: A4 landscape; margin: 14mm 12mm; }}
body {{ font-family: Arial, Helvetica, sans-serif; color:#2A2A2A; font-size:10.5px; line-height:1.4; }}
h1 {{ font-size:22px; margin:0 0 4px; }} h2 {{ font-size:15px; margin:18px 0 8px; color:#6B743F; }}
.sub {{ color:#66665D; margin-bottom:14px; }}
.kpi {{ display:flex; gap:10px; margin:10px 0 6px; }} .k {{ flex:1; background:#EFEEEB; border-radius:8px; padding:10px 12px; }}
.k b {{ display:block; font-size:22px; }} table {{ width:100%; border-collapse:collapse; }}
th {{ background:#6B743F; color:#fff; text-align:left; padding:6px; font-size:10px; }} td {{ padding:6px; border-bottom:1px solid #DDD7C1; vertical-align:top; }}
td.n {{ width:22px; color:#66665D; }} .b {{ display:inline-block; padding:2px 7px; border-radius:10px; font-size:9.5px; white-space:nowrap; }}
ul {{ margin:4px 0 0 16px; padding:0; }} li {{ margin:2px 0; }} .cols {{ display:flex; gap:18px; }} .cols>div {{ flex:1; }}
.foot {{ color:#66665D; font-size:9px; margin-top:14px; }}
</style></head><body>
<h1>SEO luxhomme.store: первый спринт</h1>
<div class=sub>Задача Битрикс24 39999 «15 критичных задач по внутреннему SEO», срок спринта 25.12.2026. Статусы на 29.12.2026, проверка сайта 29.12.</div>
<div class=kpi><div class=k><b>{cnt['done']}</b>сделано</div><div class=k><b>{cnt['part']}</b>частично: наша часть сделана, остаток на ИТ</div><div class=k><b>{cnt['no']}</b>не сделано, всё на стороне ИТ</div><div class=k><b>{cnt['chk']}</b>не проверено: нужен доступ</div></div>
<h2>Статус по задачам</h2>
<table><tr><th>№</th><th>Задача</th><th>Статус 29.12</th><th>Что сделали мы</th><th>Что осталось у ИТ</th><th>Проверка 29.12</th></tr>{rows}</table>
<div class=cols>
<div><h2>Что изменилось с 22.12</h2><ul>
<li>В sitemap добавлены 6 новинок (Lunaris, VacFlow, MixChef), статей по-прежнему 0.</li>
<li>В robots.txt появились Sitemap и Host; Clean-param нет.</li>
<li>Остальные задачи ИТ без изменений: «премиальная», llms.txt, двойной бренд в title, 3 H1, brand и FAQPage в разметке.</li>
</ul>
<h2>Почему это важно</h2><ul>
<li>38 статей декабря не попадают в sitemap: блог получил из поиска 51 визит за месяц.</li>
<li>Органика в декабре 2 710 визитов (в 1,9 раза больше ноября), почти вся брендовая.</li>
<li>Без разметки FAQ и бренда в Product сниппеты в выдаче беднее, чем могли бы быть.</li>
</ul></div>
<div><h2>Предложение на спринт 2</h2><ul>
<li><b>Срочно (до 15.01):</b> 2 «премиальная», 3 sitemap со статьями, 4 llms.txt, 18 Clean-param, 8 бренд один раз и один H1. Это небольшие правки кода и конфигурации.</li>
<li><b>До 31.01:</b> 10 разметка (brand, FAQPage), 9 вывод alt в галерее, 6 кэш и /blog, 5 скорость, 24 тексты Dual Pro.</li>
<li><b>По доступу:</b> 7 домены (проверка с компьютера), 23 Яндекс Бизнес и фид, 15 привязка Метрики к Вебмастеру.</li>
<li><b>Нужно от ИТ:</b> даты по каждому пункту; до сих пор сроки не подтверждены.</li>
</ul></div></div>
<div class=foot>Источники: проверка сайта 29.12 (curl), Яндекс Метрика 103914820, статус 22.12 (задача 39999), ТЗ разработчику v2 (16.12). PageSpeed 29.12 не замерен: исчерпан дневной лимит API.</div>
</body></html>"""
open("sprint1.html", "w", encoding="utf-8").write(html)
print(cnt)
