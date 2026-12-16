// app/not-found.tsx: страница 404 витрины Luxhommè.
// Серверный компонент, клиентского JS нет, анимации на CSS.
// Next.js сам отдает код 404 и noindex для этой страницы, когда маршрут не найден или вызван notFound().
import Link from "next/link";
import type { Metadata } from "next";
import styles from "./not-found.module.css";

export const metadata: Metadata = {
  title: "Страница не найдена | Luxhommè",
  robots: { index: false, follow: true },
};

const CATEGORIES = [
  { href: "/catalog/kofemashiny", label: "Кофемашины" },
  { href: "/catalog/aerogrili", label: "Аэрогрили" },
  { href: "/catalog/moyushchie-pylesosy", label: "Моющие пылесосы" },
  { href: "/catalog/parovye-shvabry", label: "Паровые швабры" },
  { href: "/blog", label: "Блог" },
  { href: "/delivery", label: "Доставка" },
];

function CoffeeZero() {
  return (
    <svg className={styles.cup} viewBox="0 0 200 240" aria-hidden="true" focusable="false">
      <path className={styles.steam} d="M72 92 C58 74 86 62 72 44 S84 18 74 4" />
      <path className={`${styles.steam} ${styles.steam2}`} d="M102 92 C88 72 116 60 102 40 S114 16 104 0" />
      <path className={`${styles.steam} ${styles.steam3}`} d="M132 92 C118 74 146 62 132 44 S144 18 134 4" />
      <path className={styles.handle} d="M160 122 C194 122 194 172 158 174" />
      <path className={styles.cupBody} d="M38 104 H162 V150 C162 184 136 208 100 208 C64 208 38 184 38 150 Z" />
      <ellipse className={styles.coffee} cx="100" cy="106" rx="58" ry="9" />
      <ellipse className={styles.saucer} cx="100" cy="222" rx="84" ry="12" />
    </svg>
  );
}

export default function NotFound() {
  return (
    <main className={styles.page}>
      <span className={`${styles.blob} ${styles.blobCook}`} aria-hidden="true" />
      <span className={`${styles.blob} ${styles.blobClean}`} aria-hidden="true" />
      <span className={`${styles.blob} ${styles.blobCare}`} aria-hidden="true" />

      <div className={styles.inner}>
        <p className={styles.eyebrow}>
          <span className={styles.eyebrowDot} aria-hidden="true" />
          Ошибка 404
        </p>

        <div className={styles.code} aria-hidden="true">
          <span className={styles.digit}>4</span>
          <CoffeeZero />
          <span className={styles.digit}>4</span>
        </div>
        <p className={styles.script} aria-hidden="true">а кофе ещё горячий</p>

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
          {CATEGORIES.map((c) => (
            <li key={c.href}>
              <Link className={styles.chip} href={c.href}>{c.label}</Link>
            </li>
          ))}
        </ul>
      </div>
    </main>
  );
}
