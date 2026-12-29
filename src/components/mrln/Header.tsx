import Link from "next/link";
const NAV = [
  ["/#cases", "Кейсы"],
  ["/#services", "Услуги"],
  ["/#approach", "Подход"],
  ["/#reviews", "Отзывы"],
  ["/#audit", "Аудит"],
  ["/#contact", "Контакты"],
];

export function Header() {
  return (
    <header>
      <Link className="logo" href="/">
        Merlin<b>.</b>
      </Link>
      <nav aria-label="Разделы">
        {NAV.map(([href, label]) => (
          <Link key={href} href={href}>
            {label}
          </Link>
        ))}
      </nav>
      <Link className="btn" href="/#contact">
        Обсудить проект
      </Link>
    </header>
  );
}
