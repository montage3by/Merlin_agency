"""Собирает preview.html из not-found.module.css: те же классы, разметка как в not-found.tsx. usage: python3 -I build_preview.py"""
import os
H = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(H, "not-found.module.css"), encoding="utf-8").read()
cats = [("/catalog/kofemashiny", "Кофемашины"), ("/catalog/aerogrili", "Аэрогрили"), ("/catalog/moyushchie-pylesosy", "Моющие пылесосы"),
        ("/catalog/parovye-shvabry", "Паровые швабры"), ("/blog", "Блог"), ("/delivery", "Доставка")]
chips = "\n".join(f'<li><a class="chip" href="https://luxhomme.store{h}">{l}</a></li>' for h, l in cats)
html = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Страница не найдена | Luxhommè (превью)</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600&family=Caveat:wght@500&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;background:#efeeeb}}
*{{box-sizing:border-box}}
.mockHeader{{height:76px;background:#2a2a2a;color:#fff;display:flex;align-items:center;padding:0 clamp(16px,5vw,72px);font:500 28px/1 "Onest",Arial,sans-serif;letter-spacing:-.02em}}
.mockHeader small{{margin-left:auto;font-size:13px;opacity:.6;letter-spacing:0}}
.mockFooter{{background:#cccbc9;color:#2a2a2a;font:14px/1.4 "Onest",Arial,sans-serif;padding:28px 16px;text-align:center;opacity:.8}}
p{{margin:0}}
{css}
</style></head><body>
<div class="mockHeader">luxhommè <small>шапка сайта остается как есть</small></div>
<main class="page">
  <span class="blob blobCook" aria-hidden="true"></span><span class="blob blobClean" aria-hidden="true"></span><span class="blob blobCare" aria-hidden="true"></span>
  <div class="inner">
    <p class="eyebrow"><span class="eyebrowDot" aria-hidden="true"></span>Ошибка 404</p>
    <div class="code" aria-hidden="true">
      <span class="digit">4</span>
      <svg class="cup" viewBox="0 0 200 240" aria-hidden="true" focusable="false">
        <path class="steam" d="M72 92 C58 74 86 62 72 44 S84 18 74 4"/>
        <path class="steam steam2" d="M102 92 C88 72 116 60 102 40 S114 16 104 0"/>
        <path class="steam steam3" d="M132 92 C118 74 146 62 132 44 S144 18 134 4"/>
        <path class="handle" d="M160 122 C194 122 194 172 158 174"/>
        <path class="cupBody" d="M38 104 H162 V150 C162 184 136 208 100 208 C64 208 38 184 38 150 Z"/>
        <ellipse class="coffee" cx="100" cy="106" rx="58" ry="9"/>
        <ellipse class="saucer" cx="100" cy="222" rx="84" ry="12"/>
      </svg>
      <span class="digit">4</span>
    </div>
    <p class="script" aria-hidden="true">а кофе ещё горячий</p>
    <h1 class="title">Такой страницы нет</h1>
    <p class="text">Возможно, ссылка устарела или в адресе опечатка. Всё остальное на месте: загляните в каталог или выберите раздел ниже.</p>
    <div class="actions">
      <a class="btn" href="https://luxhomme.store/catalog">Перейти в каталог</a>
      <a class="btnGhost" href="https://luxhomme.store/">На главную</a>
    </div>
    <p class="chipsLabel">Популярные разделы</p>
    <ul class="chips">
{chips}
    </ul>
  </div>
</main>
<div class="mockFooter">подвал сайта остается как есть</div>
</body></html>"""
open(os.path.join(H, "preview.html"), "w", encoding="utf-8").write(html)
print("preview.html", len(html))
