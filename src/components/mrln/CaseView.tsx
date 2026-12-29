import Link from "next/link";
import { CASES, type MrlnCase } from "@/lib/mrln-content";
import { Footer } from "./Footer";
import { Header } from "./Header";

export function CaseView({ c }: { c: MrlnCase }) {
  const others = CASES.filter((x) => x.slug !== c.slug).slice(0, 3);
  return (
    <div className="mrln">
      <Header />
      <main>
        <article className="case-page">
          <Link className="back" href="/#cases">
            ← Все кейсы
          </Link>
          <div className="dlg-top" style={{ ["--tint" as string]: c.tint }}>
            <div className="big">{c.big}</div>
            <h1 className="case-title">{c.client}</h1>
            <div className="tag">{c.tag}</div>
          </div>
          <div className="dlg-body">
            <div>
              <h2 className="sub">Задача</h2>
              <p>{c.task}</p>
            </div>
            <div>
              <h2 className="sub">Что сделали</h2>
              <ul>
                {c.done.map((d) => (
                  <li key={d}>{d}</li>
                ))}
              </ul>
            </div>
            <div>
              <h2 className="sub">Результаты</h2>
              <div className="res">
                {c.res.map((r) => (
                  <div key={r}>{r}</div>
                ))}
              </div>
            </div>
            {c.camp && <p className="camp">{c.camp}</p>}
            <a className="btn" href="#contact">
              Обсудить похожий проект
            </a>
          </div>
        </article>
        <section className="more-cases" aria-labelledby="more">
          <h2 className="cap" id="more" style={{ fontSize: "clamp(32px,4vw,52px)" }}>
            Другие <em style={{ fontStyle: "normal", color: "var(--acc)" }}>кейсы</em>
          </h2>
          <div className="grid">
            {others.map((o) => (
              <Link className="mini" key={o.slug} href={`/cases/${o.slug}`}>
                <div className="big">{o.big}</div>
                <span>{o.lbl}</span>
                <b>{o.client}</b>
              </Link>
            ))}
          </div>
        </section>
      </main>
      <Footer />
    </div>
  );
}
