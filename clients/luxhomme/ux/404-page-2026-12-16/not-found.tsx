// app/not-found.tsx: страница 404 витрины Luxhommè. Собрано build_preview.py, правки вносить там.
// Серверный компонент, клиентского JS нет, анимации на CSS.
// MODE = "all": вместо нуля по очереди кофемашина, аэрогриль, паровая швабра, виброплатформа (по 4 секунды).
// MODE = "coffee" | "aero" | "mop" | "vibro": одна картинка.
import Link from "next/link";
import type { Metadata } from "next";
import type { ReactNode } from "react";
import styles from "./not-found.module.css";

export const metadata: Metadata = {
  title: "Страница не найдена | Luxhommè",
  robots: { index: false, follow: true },
};

type Key = "coffee" | "aero" | "mop" | "vibro";
const MODE = "all" as "all" | Key;
const ORDER: Key[] = ["coffee", "aero", "mop", "vibro"];
const SLOT: Record<Key, string> = { coffee: styles.slot1, aero: styles.slot2, mop: styles.slot3, vibro: styles.slot4 };

const ILL: Record<Key, { caption: string; svg: ReactNode }> = {
  coffee: {
    caption: "а кофе ещё горячий",
    svg: (
      <>
<path className={styles.steam} d="M72 92 C58 74 86 62 72 44 S84 18 74 4" />
<path className={`${styles.steam} ${styles.steam2}`} d="M102 92 C88 72 116 60 102 40 S114 16 104 0" />
<path className={`${styles.steam} ${styles.steam3}`} d="M132 92 C118 74 146 62 132 44 S144 18 134 4" />
<path className={styles.outline} d="M160 122 C194 122 194 172 158 174" />
<path className={styles.body} d="M38 104 H162 V150 C162 184 136 208 100 208 C64 208 38 184 38 150 Z" />
<ellipse className={styles.accent} cx="100" cy="106" rx="58" ry="9" />
<ellipse className={styles.body} cx="100" cy="222" rx="84" ry="12" />
      </>
    ),
  },
  aero: {
    caption: "а ужин почти готов",
    svg: (
      <>
<path className={styles.steam} d="M74 54 C62 40 86 30 74 16 S82 4 76 -4" />
<path className={`${styles.steam} ${styles.steam2}`} d="M100 54 C88 38 112 28 100 12 S108 0 102 -8" />
<path className={`${styles.steam} ${styles.steam3}`} d="M126 54 C114 40 138 30 126 16 S134 4 128 -4" />
<rect className={styles.body} x="34" y="62" width="132" height="150" rx="22" />
<rect className={`${styles.accent} ${styles.blink}`} x="84" y="70" width="32" height="9" rx="4.5" />
<rect className={`${styles.accent} ${styles.glow}`} x="50" y="92" width="100" height="48" rx="10" />
<rect className={`${styles.accent} ${styles.glow} ${styles.glow2}`} x="50" y="150" width="100" height="48" rx="10" />
<rect className={styles.light} x="94" y="98" width="12" height="36" rx="6" />
<rect className={styles.light} x="94" y="156" width="12" height="36" rx="6" />
<rect className={styles.body} x="48" y="212" width="20" height="9" rx="3" />
<rect className={styles.body} x="132" y="212" width="20" height="9" rx="3" />
      </>
    ),
  },
  mop: {
    caption: "а полы уже чистые",
    svg: (
      <>
<path className={styles.floor} d="M14 228 H186" />
<g className={styles.sway}>
<rect className={styles.outline} x="80" y="14" width="40" height="22" rx="11" />
<rect className={styles.body} x="95" y="34" width="10" height="84" />
<rect className={styles.body} x="74" y="110" width="52" height="74" rx="20" />
<rect className={styles.accent} x="85" y="124" width="30" height="34" rx="9" />
<rect className={styles.body} x="94" y="182" width="12" height="16" />
<rect className={styles.body} x="32" y="196" width="136" height="20" rx="10" />
</g>
<circle className={styles.puff} cx="44" cy="206" r="9" />
<circle className={`${styles.puff} ${styles.puff2}`} cx="156" cy="206" r="8" />
<circle className={`${styles.puff} ${styles.puff3}`} cx="100" cy="210" r="7" />
<path className={styles.sparkle} d="M22 177 L24.5 183.5 L31 186 L24.5 188.5 L22 195 L19.5 188.5 L13 186 L19.5 183.5 Z" />
<path className={`${styles.sparkle} ${styles.sparkle2}`} d="M180 163 L182.5 169.5 L189 172 L182.5 174.5 L180 181 L177.5 174.5 L171 172 L177.5 169.5 Z" />
      </>
    ),
  },
  vibro: {
    caption: "а тренировка ждёт",
    svg: (
      <>
<path className={styles.wave} d="M60 120 Q100 94 140 120" />
<path className={`${styles.wave} ${styles.wave2}`} d="M60 120 Q100 94 140 120" />
<path className={`${styles.wave} ${styles.wave3}`} d="M60 120 Q100 94 140 120" />
<g className={styles.jitter}>
<rect className={styles.accent} x="28" y="146" width="144" height="22" rx="11" />
<ellipse className={styles.light} cx="70" cy="156" rx="16" ry="5" />
<ellipse className={styles.light} cx="130" cy="156" rx="16" ry="5" />
<rect className={styles.body} x="20" y="164" width="160" height="38" rx="19" />
<circle className={styles.light} cx="100" cy="183" r="6" />
</g>
<rect className={styles.body} x="40" y="204" width="22" height="10" rx="4" />
<rect className={styles.body} x="138" y="204" width="22" height="10" rx="4" />
      </>
    ),
  },
};

const CHIPS: { href: string; label: string; slot: Key | null }[] = [
  { href: "/catalog/kofemashiny", label: "Кофемашины", slot: "coffee" },
  { href: "/catalog/aerogrili", label: "Аэрогрили", slot: "aero" },
  { href: "/catalog/parovye-shvabry", label: "Паровые швабры", slot: "mop" },
  { href: "/products/ufit-2d", label: "Виброплатформа uFit", slot: "vibro" },
  { href: "/catalog/moyushchie-pylesosy", label: "Моющие пылесосы", slot: null },
  { href: "/blog", label: "Блог", slot: null },
];

export default function NotFound() {
  const keys = MODE === "all" ? ORDER : [MODE];
  const cycle = MODE === "all";
  return (
    <main className={styles.page}>
      <span className={`${styles.blob} ${styles.blobCook}`} aria-hidden />
      <span className={`${styles.blob} ${styles.blobClean}`} aria-hidden />
      <span className={`${styles.blob} ${styles.blobCare}`} aria-hidden />
      <div className={styles.inner}>
        <p className={styles.eyebrow}>
          <span className={styles.eyebrowDot} aria-hidden />
          Ошибка 404
        </p>
        <div className={styles.code} aria-hidden>
          <span className={styles.digit}>4</span>
          <span className={styles.zero}>
            {keys.map((k) => (
              <svg key={k} className={cycle ? `${styles.ill} ${styles.illCycle} ${SLOT[k]}` : styles.ill} viewBox="0 0 200 240" aria-hidden>
                {ILL[k].svg}
              </svg>
            ))}
          </span>
          <span className={styles.digit}>4</span>
        </div>
        <div className={styles.captions} aria-hidden>
          {keys.map((k) => (
            <p key={k} className={cycle ? `${styles.script} ${styles.scriptCycle} ${SLOT[k]}` : styles.script}>{ILL[k].caption}</p>
          ))}
        </div>
        <h1 className={styles.title}>Такой страницы нет</h1>
        <p className={styles.text}>
          Возможно, ссылка устарела или в адресе опечатка. Всё остальное на месте: загляните в каталог
          или выберите раздел ниже.
        </p>
        <div className={styles.actions}>
          <Link className={styles.btn} href="/catalog">Перейти в каталог</Link>
          <Link className={styles.btnGhost} href="/">На главную</Link>
        </div>
        <p className={styles.chipsLabel}>Популярные разделы</p>
        <ul className={styles.chips}>
          {CHIPS.map((c) => {
            let cls = styles.chip;
            if (c.slot && cycle) cls += ` ${styles.chipCycle} ${SLOT[c.slot]}`;
            if (c.slot && !cycle && c.slot === MODE) cls += ` ${styles.chipActive}`;
            return (
              <li key={c.href}>
                <Link className={cls} href={c.href}>{c.label}</Link>
              </li>
            );
          })}
        </ul>
      </div>
    </main>
  );
}
