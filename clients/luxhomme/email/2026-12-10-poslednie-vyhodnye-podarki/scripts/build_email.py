"""Письмо «Последние выходные на подарки» по базе сайта (Битрикс24, отправка 10.12.2026, задача 39825).
Оффер: NEWYEAR20, −20% на весь заказ до 31.12 (тот же, что в рекламе). Повод «последние выходные»: 12–13.12 последние
выходные, когда заказ попадает в розыгрыш 100 000 ₽ на Ozon (покупки до 23:59 14.12, правила /rozygrysh-pravila).
Вёрстка и цвета как в письме розыгрыша 07.12 (гайдлайн: зелёный #6B743F, текст #2A2A2A, «Luxhommè» без капса).

Промокод в письме копируется выделением: почтовые клиенты не выполняют JavaScript, поэтому кнопки «Скопировать в буфер»
в письме быть не может. Код стоит в ячейке с user-select:all, NEWYEAR20 одно слово: долгое нажатие на телефоне или
двойной щелчок на компьютере выделяют его целиком. Сайт не применяет промокод из ссылки (?promo= проверено 10.12).

Картинки товаров уже в медиатеке WP (письма 27.11 и 30.11). Логотип images/luxhomme-email-logo-white.png в медиатеке
не найден (404 на 10.12): загрузить в WP или в Битрикс24 и поставить адрес в LOGO_URL.

usage: python3 -I scripts/build_email.py
  -> email-bitrix24.html, Luxhomme_email_preview.html (картинки внутри), kopirovat-html-i-temy.html (кнопки копирования)"""
import base64, html as H, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://luxhomme.store"
UP = SITE + "/wp-content/uploads/"
CAMPAIGN = "podarki_vyhodnye_2026_12_10"
INK, BG, OUTER, MUTED, GREEN, SAND, BEIGE = "#2A2A2A", "#EFEEEB", "#E1DFDA", "#78746A", "#6B743F", "#DDD7C1", "#E8E4DA"
LOGO_URL = UP + "2026/12/luxhomme-email-logo-white.png"  # загрузить файл до отправки
LOGO_FILE = "luxhomme-email-logo-white.png"
RULES = SITE + "/rozygrysh-pravila"
CODE = "NEWYEAR20"

# (тема, прехедер); первая стоит в HTML
SUBJECTS = [
    ("Последние выходные на подарки: −20% на весь заказ",
     "Промокод NEWYEAR20 внутри. Заказы до 14 декабря участвуют в розыгрыше 100 000 ₽ на Ozon."),
    ("Список подарков можно закрыть за выходные",
     "Кофемашины, аэрогрили и пылесосы Luxhommè со скидкой 20% по промокоду NEWYEAR20."),
    ("Подарок со скидкой 20% и шанс на 100 000 ₽",
     "Оформите заказ до 14 декабря: промокод NEWYEAR20 и розыгрыш сертификата Ozon."),
]
SUBJECT, PREHEADER = SUBJECTS[0]

# (slug, кому, название, текст, файл в медиатеке 2026/11/)
GIFTS = [
    ("caffio-professional", "Тем, кто любит кофе", "Кофемашина Caffio&nbsp;Professional",
     "Рожковая, помпа 20 бар и автоматический капучинатор. Молотый кофе, капсулы и чалды.",
     "luxhomme-email-bf-2026-11-27-caffio-professional.jpg"),
    ("airgrill-dual-pro", "Тем, кто готовит на всю семью", "Аэрогриль AirChef&nbsp;Dual&nbsp;Pro",
     "Две независимые чаши на 7 и 5 литров, у каждой свой нагреватель. Ужин и гарнир за один подход.",
     "luxhomme-email-bf-2026-11-30-airgrill-dual-pro.jpg"),
    ("kompaktnyj-moyushhij-pylesos-cleneo-pro", "Тем, у кого диван и ковры", "Моющий пылесос Cleneo&nbsp;Pro",
     "Чистит мягкую мебель, ковры и салон машины, подаёт пар. Бак чистой воды 1,8 литра, 11 насадок.",
     "luxhomme-email-bf-2026-11-27-kompaktnyj-moyushhij-pylesos-cleneo-pro.jpg"),
    ("vertikalnyj-suhoj-pylesos-aerlyn", "Тем, кто убирает каждый день", "Пылесос Aerlyn",
     "Беспроводной, до 60 минут работы, мощность всасывания до 35&nbsp;000&nbsp;Па.",
     "luxhomme-email-bf-2026-11-27-vertikalnyj-suhoj-pylesos-aerlyn.jpg"),
    ("vertikalnyj-moyushhij-pylesos-aqvion-pro", "Тем, кто моет полы без ведра", "Моющий пылесос Aqvion&nbsp;Pro",
     "Пылесосит и моет за один проход. Самоочистка и сушка щётки на базе.",
     "luxhomme-email-bf-2026-11-27-vertikalnyj-moyushhij-pylesos-aqvion-pro.jpg"),
    ("sc-100", "Тем, кто готовит дом к празднику", "Паровая швабра <span style=\"white-space:nowrap;\">SC-100&nbsp;Max</span>",
     "Пар до 150&nbsp;°C и 9 насадок. Моет пол, окна и кухню.",
     "luxhomme-email-bf-2026-11-30-sc-100.jpg"),
]


def utm(path, content):
    sep = "&amp;" if "?" in path else "?"
    return f"{SITE}{path}{sep}utm_source=crm&amp;utm_medium=email&amp;utm_campaign={CAMPAIGN}&amp;utm_content={content}"


def button(href, label, bg=INK, color="#FFFFFF"):
    return (f'<table role="presentation" cellspacing="0" cellpadding="0" border="0"><tr><td bgcolor="{bg}" style="border-radius:10px;mso-padding-alt:16px 24px;">'
            f'<a href="{href}" style="display:inline-block;padding:16px 24px;font-size:16px;line-height:22px;font-weight:bold;text-decoration:none;color:{color};">{label}</a></td></tr></table>')


def code_box(hint_color, label_color, label=True):
    """Промокод: ячейка выделяется целиком (user-select:all), под ней подсказка, как скопировать."""
    head = f'<p style="margin:0 0 8px;font-size:13px;line-height:18px;color:{label_color};">Промокод на −20% ко всему заказу</p>' if label else ''
    return (head + f'<table role="presentation" cellspacing="0" cellpadding="0" border="0" style="margin:0 0 10px;"><tr>'
            f'<td class="code" align="center" bgcolor="#FFFFFF" style="padding:14px 28px;border:2px dashed {GREEN};border-radius:12px;'
            f'font-family:Arial,Helvetica,sans-serif;font-size:32px;line-height:38px;font-weight:bold;letter-spacing:3px;color:{INK};'
            f'-webkit-user-select:all;-moz-user-select:all;user-select:all;cursor:text;">{CODE}</td></tr></table>'
            f'<p style="margin:0 0 24px;font-size:13px;line-height:19px;color:{hint_color};">Чтобы скопировать, удерживайте код на телефоне или дважды щёлкните по нему на компьютере. Вставьте в поле «Промокод» при оформлении заказа.</p>')


def gift_card(slug, who, name, text, fn):
    link = utm("/products/" + slug, slug)
    alt = f"{H.unescape(re.sub(r'<[^>]+>', '', name)).replace(chr(160), ' ')} Luxhommè"
    return (f'<td class="half" width="50%" valign="top" style="padding:7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="#FFFFFF" style="table-layout:fixed;border-radius:14px;">'
            f'<tr><td height="286" style="height:286px;line-height:0;"><a href="{link}"><img src="{UP}2026/11/{fn}" width="258" height="286" alt="{H.escape(alt)}" style="display:block;width:100%;height:286px;object-fit:cover;border-radius:14px 14px 0 0;"></a></td></tr>'
            f'<tr><td style="padding:18px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">'
            f'<tr><td height="22" valign="top" style="height:22px;font-size:13px;line-height:18px;color:{GREEN};font-weight:bold;">{who}</td></tr>'
            f'<tr><td height="54" valign="top" style="height:54px;font-size:19px;line-height:25px;font-weight:bold;">{name}</td></tr>'
            f'<tr><td height="88" valign="top" style="height:88px;font-size:14px;line-height:21px;">{text}</td></tr>'
            f'<tr><td height="25" valign="bottom" style="height:25px;"><a href="{link}" style="font-size:15px;line-height:22px;font-weight:bold;color:{INK};text-decoration:underline;">Смотреть на сайте →</a></td></tr>'
            f'</table></td></tr></table></td>')


def reason(title, text):
    return (f'<td class="half" width="50%" valign="top" style="padding:0 7px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr>'
            f'<td bgcolor="#FFFFFF" style="border-radius:12px;padding:20px;"><p style="margin:0 0 8px;font-size:17px;line-height:24px;font-weight:bold;">{title}</p>'
            f'<p style="margin:0;font-size:15px;line-height:23px;">{text}</p></td></tr></table></td>')


def date_tile(d, m, lbl):
    return (f'<td class="half" width="50%" valign="top" style="padding:0 5px;"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" bgcolor="#FFFFFF" style="border-radius:12px;padding:14px 10px;">'
            f'<div style="font-size:34px;line-height:38px;font-weight:bold;">{d}</div><div style="font-size:13px;line-height:18px;color:{MUTED};">{m}</div>'
            f'<div style="font-size:14px;line-height:20px;font-weight:bold;padding-top:6px;">{lbl}</div></td></tr></table></td>')


def build():
    rows = "".join(f'<tr>{gift_card(*GIFTS[i])}{gift_card(*GIFTS[i + 1])}</tr>' for i in range(0, len(GIFTS), 2))
    body = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{SUBJECT}</title>
<!-- ТЕМА: {SUBJECT}
ПРЕХЕДЕР: {PREHEADER} -->
<style>body{{margin:0;padding:0;background:{OUTER};color:{INK};font-family:Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%;}}table{{border-collapse:separate;border-spacing:0;}}img{{border:0;outline:none;}}a{{color:inherit;}}.code{{-webkit-user-select:all;user-select:all;}}@media screen and (max-width:620px){{.wrap{{width:100%!important;}}.pad{{padding:26px 22px!important;}}.headline{{font-size:36px!important;line-height:41px!important;}}.half{{display:block!important;width:100%!important;box-sizing:border-box!important;padding:7px 0!important;}}.code{{font-size:28px!important;padding:12px 22px!important;}}.in{{margin-left:0!important;margin-right:0!important;}}}}</style></head>
<body><div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;overflow:hidden;mso-hide:all;">{PREHEADER}</div>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" bgcolor="{OUTER}"><tr><td align="center" style="padding:16px 8px;">
<table class="wrap" role="presentation" width="600" cellspacing="0" cellpadding="0" border="0" bgcolor="{BG}" style="width:600px;max-width:600px;">
<tr><td class="pad" bgcolor="{GREEN}" style="padding:32px 36px 36px;color:#FFFFFF;">
<a href="{utm("/", "logo")}"><img src="{LOGO_URL}" width="160" height="26" alt="Luxhommè" style="display:block;width:160px;height:26px;margin:0 0 30px;"></a>
<p style="margin:0 0 14px;font-size:15px;line-height:21px;color:{SAND};">Подарки к Новому году</p>
<h1 class="headline" style="margin:0 0 18px;font-size:46px;line-height:51px;font-weight:bold;color:#FFFFFF;">Последние выходные на&nbsp;подарки</h1>
<p style="margin:0 0 26px;font-size:17px;line-height:26px;color:{BG};">Соберите список за выходные: скидка 20% на весь заказ по промокоду. А заказы до 14&nbsp;декабря ещё и участвуют в розыгрыше 100&nbsp;000&nbsp;₽ на Ozon.</p>
{code_box(BG, SAND)}
{button(utm("/catalog", "hero"), "Выбрать подарки", BG, INK)}
</td></tr>
<tr><td class="pad" style="padding:34px 29px 26px;">
<h2 class="in" style="margin:0 7px 18px;font-size:27px;line-height:33px;">Почему в эти выходные</h2>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;"><tr>
{reason("Скидка 20% на всё", f"Промокод {CODE} действует на весь заказ на luxhomme.store до 31&nbsp;декабря.")}
{reason("Розыгрыш 100&nbsp;000&nbsp;₽", "Заказы до 14&nbsp;декабря участвуют в розыгрыше сертификата Ozon. Эти выходные последние, чтобы успеть.")}
</tr></table>
</td></tr>
<tr><td class="pad" style="padding:6px 23px 30px;"><h2 class="in" style="margin:0 7px 6px;font-size:27px;line-height:33px;">Кому что подарить</h2>
<p class="in" style="margin:0 7px 16px;font-size:15px;line-height:23px;color:{MUTED};">Техника, которой пользуются каждый день, а не убирают в шкаф после праздников.</p>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;">{rows}</table></td></tr>
<tr><td class="pad" bgcolor="{BEIGE}" style="padding:30px 36px 14px;"><p style="margin:0 0 10px;font-size:14px;line-height:20px;color:#696658;">Розыгрыш для покупателей сайта</p>
<h2 style="margin:0 0 14px;font-size:25px;line-height:31px;">Заказ до 14 декабря участвует в&nbsp;розыгрыше</h2>
<p style="margin:0 0 20px;font-size:16px;line-height:24px;">Главный приз: сертификат Ozon на 100&nbsp;000&nbsp;₽. Ещё разыгрываем аэрогриль AirChef Dual Pro и пылесос Aerlyn. Регистрироваться не нужно, заказ с промокодом тоже участвует. Получить заказ нужно до 21&nbsp;декабря.</p>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="table-layout:fixed;margin:0 0 16px;"><tr>{date_tile("14", "декабря", "последний день заказов")}{date_tile("21", "декабря", "получить заказ и итоги")}</tr></table>
<p style="margin:0 0 18px;font-size:14px;line-height:21px;"><a href="{RULES}?utm_source=crm&amp;utm_medium=email&amp;utm_campaign={CAMPAIGN}&amp;utm_content=rules" style="color:{INK};text-decoration:underline;">Правила розыгрыша</a></p>
</td></tr>
<tr><td class="pad" bgcolor="{INK}" style="padding:32px 36px;color:#FFFFFF;">
<p style="margin:0 0 10px;font-size:14px;line-height:20px;color:{SAND};">Не потеряйте промокод</p>
<p style="margin:0 0 20px;font-size:26px;line-height:33px;font-weight:bold;">Скидка 20% на весь заказ до 31&nbsp;декабря</p>
{code_box(BG, SAND, label=False)}
{button(utm("/catalog", "promo"), "Перейти в каталог", GREEN)}
</td></tr>
<tr><td style="padding:24px 30px 30px;font-size:12px;line-height:18px;color:#66665D;"><p style="margin:0 0 12px;">Промокод {CODE} даёт скидку 20% на заказ на сайте luxhomme.store и действует до 31 декабря 2026 года.</p><p style="margin:0 0 12px;">Акция «Готовим дом к празднику». Покупки для участия: с 00:00 9 ноября по 23:59 14 декабря 2026 года (мск) на сайте luxhomme.store, заказ нужно получить до 23:59 21 декабря 2026 года (мск). Победители определяются 21 декабря 2026 года. Участвуют покупатели старше 18 лет. Призы: подарочный сертификат Ozon на 100&nbsp;000&nbsp;₽, аэрогриль AirChef Dual Pro, пылесос Aerlyn; вручение до 21 января 2027 года, доставка по России или самовывоз в Казани. Стоимость приза облагается НДФЛ 35% (необлагаемая сумма 4&nbsp;000&nbsp;₽), налог победитель уплачивает сам по уведомлению налоговой.</p><p style="margin:0 0 16px;">Информация об организаторе, правилах, количестве призов, сроках, месте и порядке их получения: <a href="{RULES}" style="color:#66665D;text-decoration:underline;">luxhomme.store/rozygrysh-pravila</a></p><p style="margin:0 0 16px;">Поможем с выбором: <a href="mailto:care@luxhomme.store" style="color:{INK};">care@luxhomme.store</a></p><p style="margin:0 0 12px;">Вы получили это письмо, потому что подписались на рассылку Luxhommè.<br><a href="#UNSUBSCRIBE_LINK#" style="color:#66665D;text-decoration:underline;">Отписаться от рассылки</a></p><p style="margin:0;font-size:10px;line-height:15px;">ООО «САУДАГАР Е-КОМ», ИНН 1686050910<br>420061, Казань, ул. Николая Ершова, дом 62, помещение 10</p></td></tr>
</table></td></tr></table></body></html>
"""
    for s, p in SUBJECTS:
        for t in (s, p):
            assert "—" not in t and "LUXHOMM" not in t and "преми" not in t.lower(), t
    assert "—" not in body, "длинное тире"
    assert "LUXHOMM" not in body and "#DAE54B" not in body, "бренд капсом или старый салатовый"
    assert "премиал" not in body.lower() and "премиум" not in body.lower()
    open(os.path.join(ROOT, "email-bitrix24.html"), "w", encoding="utf-8").write(body)

    def b64(fn, mime):
        return f"data:{mime};base64," + base64.b64encode(open(os.path.join(ROOT, "images", fn), "rb").read()).decode()
    prev = body.replace(LOGO_URL, b64(LOGO_FILE, "image/png"))
    for *_, fn in GIFTS:
        prev = prev.replace(f"{UP}2026/11/{fn}", b64(fn, "image/jpeg"))
    open(os.path.join(ROOT, "Luxhomme_email_preview.html"), "w", encoding="utf-8").write(prev)

    # Страница для Ираклия: копировать HTML, темы и прехедеры одной кнопкой, ниже превью письма
    items = [("HTML письма для Битрикс24", body, True)] + \
            [(f"Тема {i + 1}" + (" (стоит в HTML)" if i == 0 else ""), s, False) for i, (s, _) in enumerate(SUBJECTS)] + \
            [(f"Прехедер {i + 1}", p, False) for i, (_, p) in enumerate(SUBJECTS)] + \
            [("Промокод", CODE, False)]
    blocks = "".join(
        f'<div class="row"><div class="lbl">{H.escape(lbl)}</div><div class="val">{"<em>" + str(len(val) // 1024) + " КБ кода</em>" if big else H.escape(val)}</div>'
        f'<button data-i="{i}">Скопировать</button></div>' for i, (lbl, val, big) in enumerate(items))
    helper = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Письмо 10.12: копирование</title>
<style>body{{margin:0;background:{BG};color:{INK};font:15px/1.45 Arial,Helvetica,sans-serif}}main{{max-width:760px;margin:0 auto;padding:20px 16px 40px}}h1{{font-size:20px;margin:0 0 14px}}
.row{{display:flex;gap:12px;align-items:center;background:#fff;border-radius:10px;padding:12px 14px;margin:0 0 8px}}.lbl{{flex:0 0 150px;color:{MUTED};font-size:13px}}.val{{flex:1;min-width:0;overflow-wrap:anywhere}}
button{{flex:0 0 auto;background:{GREEN};color:#fff;border:0;border-radius:8px;padding:9px 14px;font:bold 14px Arial,sans-serif;cursor:pointer}}button.ok{{background:{INK}}}
iframe{{width:100%;height:1400px;border:0;border-radius:10px;background:#fff;margin-top:14px}}@media(max-width:560px){{.row{{flex-wrap:wrap}}.lbl{{flex-basis:100%}}}}</style></head>
<body><main><h1>Письмо «Последние выходные на подарки», 10.12</h1>{blocks}<iframe title="Превью письма" srcdoc="{H.escape(prev)}"></iframe></main>
<script>const V={json.dumps([v for _, v, _ in items], ensure_ascii=False).replace("</", "<\\/")};
function cp(t){{if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(t).catch(()=>fb(t));fb(t);return Promise.resolve()}}
function fb(t){{const a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{{document.execCommand('copy')}}catch(e){{}}a.remove()}}
document.querySelectorAll('button').forEach(b=>b.onclick=()=>cp(V[b.dataset.i]).then(()=>{{b.textContent='Скопировано';b.classList.add('ok');setTimeout(()=>{{b.textContent='Скопировать';b.classList.remove('ok')}},1600)}}));</script></body></html>"""
    open(os.path.join(ROOT, "kopirovat-html-i-temy.html"), "w", encoding="utf-8").write(helper)
    print("html:", len(body) // 1024, "КБ; превью:", len(prev) // 1024, "КБ")


if __name__ == "__main__":
    build()
