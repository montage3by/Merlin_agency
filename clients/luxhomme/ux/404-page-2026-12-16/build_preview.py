"""Собирает страницу 404 из одного описания: not-found.tsx (Next.js), preview.html (с условной шапкой),
404.html (все 4 категории по очереди) и 4 статичные версии под категорию. usage: python3 -I build_preview.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(H, "not-found.module.css"), encoding="utf-8").read()

# viewBox 0 0 200 240 у всех картинок: по размеру как цифра
ILL = {
 "coffee": ("а кофе ещё горячий", """
<path class="steam" d="M72 92 C58 74 86 62 72 44 S84 18 74 4"/>
<path class="steam steam2" d="M102 92 C88 72 116 60 102 40 S114 16 104 0"/>
<path class="steam steam3" d="M132 92 C118 74 146 62 132 44 S144 18 134 4"/>
<path class="outline" d="M160 122 C194 122 194 172 158 174"/>
<path class="body" d="M38 104 H162 V150 C162 184 136 208 100 208 C64 208 38 184 38 150 Z"/>
<ellipse class="accent" cx="100" cy="106" rx="58" ry="9"/>
<ellipse class="body" cx="100" cy="222" rx="84" ry="12"/>"""),
 "aero": ("а ужин почти готов", """
<path class="steam" d="M74 54 C62 40 86 30 74 16 S82 4 76 -4"/>
<path class="steam steam2" d="M100 54 C88 38 112 28 100 12 S108 0 102 -8"/>
<path class="steam steam3" d="M126 54 C114 40 138 30 126 16 S134 4 128 -4"/>
<rect class="body" x="34" y="62" width="132" height="150" rx="22"/>
<rect class="accent blink" x="84" y="70" width="32" height="9" rx="4.5"/>
<rect class="accent glow" x="50" y="92" width="100" height="48" rx="10"/>
<rect class="accent glow glow2" x="50" y="150" width="100" height="48" rx="10"/>
<rect class="light" x="94" y="98" width="12" height="36" rx="6"/>
<rect class="light" x="94" y="156" width="12" height="36" rx="6"/>
<rect class="body" x="48" y="212" width="20" height="9" rx="3"/>
<rect class="body" x="132" y="212" width="20" height="9" rx="3"/>"""),
 "mop": ("а полы уже чистые", """
<path class="floor" d="M14 228 H186"/>
<g class="sway">
<rect class="outline" x="80" y="14" width="40" height="22" rx="11"/>
<rect class="body" x="95" y="34" width="10" height="84"/>
<rect class="body" x="74" y="110" width="52" height="74" rx="20"/>
<rect class="accent" x="85" y="124" width="30" height="34" rx="9"/>
<rect class="body" x="94" y="182" width="12" height="16"/>
<rect class="body" x="32" y="196" width="136" height="20" rx="10"/>
</g>
<circle class="puff" cx="44" cy="206" r="9"/>
<circle class="puff puff2" cx="156" cy="206" r="8"/>
<circle class="puff puff3" cx="100" cy="210" r="7"/>
<path class="sparkle" d="M22 177 L24.5 183.5 L31 186 L24.5 188.5 L22 195 L19.5 188.5 L13 186 L19.5 183.5 Z"/>
<path class="sparkle sparkle2" d="M180 163 L182.5 169.5 L189 172 L182.5 174.5 L180 181 L177.5 174.5 L171 172 L177.5 169.5 Z"/>"""),
 "vibro": ("а тренировка ждёт", """
<path class="wave" d="M60 120 Q100 94 140 120"/>
<path class="wave wave2" d="M60 120 Q100 94 140 120"/>
<path class="wave wave3" d="M60 120 Q100 94 140 120"/>
<g class="jitter">
<rect class="accent" x="28" y="146" width="144" height="22" rx="11"/>
<ellipse class="light" cx="70" cy="156" rx="16" ry="5"/>
<ellipse class="light" cx="130" cy="156" rx="16" ry="5"/>
<rect class="body" x="20" y="164" width="160" height="38" rx="19"/>
<circle class="light" cx="100" cy="183" r="6"/>
</g>
<rect class="body" x="40" y="204" width="22" height="10" rx="4"/>
<rect class="body" x="138" y="204" width="22" height="10" rx="4"/>"""),
}
ORDER = ["coffee", "aero", "mop", "vibro"]
CHIPS = [("/catalog/kofemashiny", "Кофемашины", "coffee"), ("/catalog/aerogrili", "Аэрогрили", "aero"),
         ("/catalog/parovye-shvabry", "Паровые швабры", "mop"), ("/products/ufit-2d", "Виброплатформа uFit", "vibro"),
         ("/catalog/moyushchie-pylesosy", "Моющие пылесосы", None), ("/blog", "Блог", None)]
SLOT = {k: f"slot{i+1}" for i, k in enumerate(ORDER)}

def markup(only=None, host=""):
    keys = ORDER if only is None else [only]
    ills, caps = [], []
    for k in keys:
        c = "ill" if only else f"ill illCycle {SLOT[k]}"
        ills.append(f'<svg class="{c}" viewBox="0 0 200 240" aria-hidden="true" focusable="false">{ILL[k][1]}\n</svg>')
        c = "script" if only else f"script scriptCycle {SLOT[k]}"
        caps.append(f'<p class="{c}">{ILL[k][0]}</p>')
    chips = []
    for href, label, k in CHIPS:
        c = "chip"
        if k and only is None: c += f" chipCycle {SLOT[k]}"
        if k and only == k: c += " chipActive"
        chips.append(f'<li><a class="{c}" href="{host}{href}">{label}</a></li>')
    return f"""<main class="page">
  <span class="blob blobCook" aria-hidden="true"></span><span class="blob blobClean" aria-hidden="true"></span><span class="blob blobCare" aria-hidden="true"></span>
  <div class="inner">
    <p class="eyebrow"><span class="eyebrowDot" aria-hidden="true"></span>Ошибка 404</p>
    <div class="code" aria-hidden="true">
      <span class="digit">4</span>
      <span class="zero">{''.join(ills)}</span>
      <span class="digit">4</span>
    </div>
    <div class="captions" aria-hidden="true">{''.join(caps)}</div>
    <h1 class="title">Такой страницы нет</h1>
    <p class="text">Возможно, ссылка устарела или в адресе опечатка. Всё остальное на месте: загляните в каталог или выберите раздел ниже.</p>
    <div class="actions">
      <a class="btn" href="{host}/catalog">Перейти в каталог</a>
      <a class="btnGhost" href="{host}/">На главную</a>
    </div>
    <p class="chipsLabel">Популярные разделы</p>
    <ul class="chips">
      {chr(10).join(chips)}
    </ul>
  </div>
</main>"""

def page(only=None, mock=False, title="Страница не найдена | Luxhommè"):
    head = '<div class="mockHeader">luxhommè <small>шапка сайта остается как есть</small></div>\n' if mock else ""
    foot = '\n<div class="mockFooter">подвал сайта остается как есть</div>' if mock else ""
    mockcss = """.mockHeader{height:76px;background:#2a2a2a;color:#fff;display:flex;align-items:center;padding:0 clamp(16px,5vw,72px);font:500 28px/1 "Onest",Arial,sans-serif;letter-spacing:-.02em}
.mockHeader small{margin-left:auto;font-size:13px;opacity:.6;letter-spacing:0}
.mockFooter{background:#cccbc9;color:#2a2a2a;font:14px/1.4 "Onest",Arial,sans-serif;padding:28px 16px;text-align:center;opacity:.8}
""" if mock else ""
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600&family=Caveat:wght@500&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;background:#efeeeb}}
*{{box-sizing:border-box}}
p{{margin:0}}
{mockcss}{css}
</style></head><body>
{head}{markup(only, "https://luxhomme.store")}{foot}
</body></html>"""

def write(name, text):
    open(os.path.join(H, name), "w", encoding="utf-8").write(text); print(name, len(text))

write("preview.html", page(mock=True, title="Страница не найдена | Luxhommè (превью)"))
write("404.html", page())
for k, fn in (("coffee", "404-kofemashiny.html"), ("aero", "404-aerogrili.html"), ("mop", "404-parovye-shvabry.html"), ("vibro", "404-vibroplatforma.html")):
    write(fn, page(only=k))

# not-found.tsx из той же разметки
def jsx(s):
    s = re.sub(r'class="([^"]+)"', lambda m: "className={" + ("styles." + m.group(1) if " " not in m.group(1) else
               "`" + " ".join("${styles." + c + "}" for c in m.group(1).split()) + "`") + "}", s)
    s = s.replace('aria-hidden="true"', "aria-hidden").replace(' focusable="false"', "").replace("<path ", "<path ").replace('"/>', '" />')
    return s
ill_js = ",\n".join(f'  {k}: {{\n    caption: "{ILL[k][0]}",\n    svg: (\n      <>{jsx(ILL[k][1])}\n      </>\n    ),\n  }}' for k in ORDER)
chips_js = ",\n".join(f'  {{ href: "{h}", label: "{l}", slot: {repr(k) if k else "null"} }}'.replace("'", '"') for h, l, k in CHIPS)
tsx = f'''// app/not-found.tsx: страница 404 витрины Luxhommè. Собрано build_preview.py, правки вносить там.
// Серверный компонент, клиентского JS нет, анимации на CSS.
// MODE = "all": вместо нуля по очереди кофемашина, аэрогриль, паровая швабра, виброплатформа (по 4 секунды).
// MODE = "coffee" | "aero" | "mop" | "vibro": одна картинка.
import Link from "next/link";
import type {{ Metadata }} from "next";
import type {{ ReactNode }} from "react";
import styles from "./not-found.module.css";

export const metadata: Metadata = {{
  title: "Страница не найдена | Luxhommè",
  robots: {{ index: false, follow: true }},
}};

type Key = "coffee" | "aero" | "mop" | "vibro";
const MODE = "all" as "all" | Key;
const ORDER: Key[] = ["coffee", "aero", "mop", "vibro"];
const SLOT: Record<Key, string> = {{ coffee: styles.slot1 ?? "", aero: styles.slot2, mop: styles.slot3, vibro: styles.slot4 }};

const ILL: Record<Key, {{ caption: string; svg: ReactNode }}> = {{
{ill_js},
}};

const CHIPS: {{ href: string; label: string; slot: Key | null }}[] = [
{chips_js},
];

export default function NotFound() {{
  const keys = MODE === "all" ? ORDER : [MODE];
  const cycle = MODE === "all";
  return (
    <main className={{styles.page}}>
      <span className={{`${{styles.blob}} ${{styles.blobCook}}`}} aria-hidden />
      <span className={{`${{styles.blob}} ${{styles.blobClean}}`}} aria-hidden />
      <span className={{`${{styles.blob}} ${{styles.blobCare}}`}} aria-hidden />
      <div className={{styles.inner}}>
        <p className={{styles.eyebrow}}>
          <span className={{styles.eyebrowDot}} aria-hidden />
          Ошибка 404
        </p>
        <div className={{styles.code}} aria-hidden>
          <span className={{styles.digit}}>4</span>
          <span className={{styles.zero}}>
            {{keys.map((k) => (
              <svg key={{k}} className={{cycle ? `${{styles.ill}} ${{styles.illCycle}} ${{SLOT[k]}}` : styles.ill}} viewBox="0 0 200 240" aria-hidden>
                {{ILL[k].svg}}
              </svg>
            ))}}
          </span>
          <span className={{styles.digit}}>4</span>
        </div>
        <div className={{styles.captions}} aria-hidden>
          {{keys.map((k) => (
            <p key={{k}} className={{cycle ? `${{styles.script}} ${{styles.scriptCycle}} ${{SLOT[k]}}` : styles.script}}>{{ILL[k].caption}}</p>
          ))}}
        </div>
        <h1 className={{styles.title}}>Такой страницы нет</h1>
        <p className={{styles.text}}>
          Возможно, ссылка устарела или в адресе опечатка. Всё остальное на месте: загляните в каталог
          или выберите раздел ниже.
        </p>
        <div className={{styles.actions}}>
          <Link className={{styles.btn}} href="/catalog">Перейти в каталог</Link>
          <Link className={{styles.btnGhost}} href="/">На главную</Link>
        </div>
        <p className={{styles.chipsLabel}}>Популярные разделы</p>
        <ul className={{styles.chips}}>
          {{CHIPS.map((c) => {{
            let cls = styles.chip;
            if (c.slot && cycle) cls += ` ${{styles.chipCycle}} ${{SLOT[c.slot]}}`;
            if (c.slot && !cycle && c.slot === MODE) cls += ` ${{styles.chipActive}}`;
            return (
              <li key={{c.href}}>
                <Link className={{cls}} href={{c.href}}>{{c.label}}</Link>
              </li>
            );
          }})}}
        </ul>
      </div>
    </main>
  );
}}
'''
tsx = tsx.replace('coffee: styles.slot1 ?? ""', "coffee: styles.slot1")
write("not-found.tsx", tsx)
