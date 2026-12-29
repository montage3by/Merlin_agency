import {
  CASES,
  CLIENTS,
  CONTACTS,
  FAQ,
  GEO,
  NICHES,
  REVIEWS,
  SERVICES,
  STEPS,
  TRAITS,
} from "@/lib/mrln-content";
import { AuditBlockForm } from "./AuditBlockForm";
import { CasesCarousel } from "./CasesCarousel";
import { Footer } from "./Footer";
import { Header } from "./Header";

export function Landing() {
  return (
    <div className="mrln">
      <Header />
      <main id="top">
        <section className="hero">
          <div className="wrap">
            <div className="orb" aria-hidden="true">
              <div className="ring r2" />
              <div className="ring" />
              <div className="ball" />
              <div className="chip c1">
                <b>CPA $18</b>клиника, ОАЭ
              </div>
              <div className="chip c2">
                <b>5% → 20%</b>лид в оплату, EdTech
              </div>
              <div className="chip c3">
                <b>−23% CPL</b>недвижимость, Кипр
              </div>
            </div>
            <div className="brk">
              <span>[ Performance studio ]</span>
            </div>
            <p className="cap mega">
              Merlin<b>.</b>
            </p>
            <div className="hero-sub">
              <div>
                <h1>Связки, которые продают</h1>
                <p>
                  Строим воронки под ваши KPI: от гипотез и креативов до сквозной аналитики и
                  отчётности. Контекст, SEO, таргет, маркетплейсы и аналитика в одних руках.
                </p>
              </div>
              <div className="hero-cta">
                <a className="btn" href="#contact">
                  Обсудить проект
                </a>
                <a className="btn ghost" href="#audit">
                  Бесплатный аудит
                </a>
              </div>
            </div>
            <div className="bar">
              <p className="cap">
                Приводим <span>клиентов,</span>
                <br />а не просто клики
              </p>
              <div className="soc">
                <a href={CONTACTS.telegram.href} aria-label="Telegram">
                  TG
                </a>
                <a href={CONTACTS.whatsapp.href} aria-label="WhatsApp">
                  WA
                </a>
              </div>
              <a className="btn" href="#contact">
                Оставить заявку
              </a>
            </div>
          </div>
        </section>

        <section className="clients" aria-labelledby="cl">
          <div className="wrap">
            <h2 className="cap" id="cl">
              Бизнесы, <em>которые нам доверились</em>
            </h2>
            <p>и получили результат в заявках и продажах</p>
          </div>
          <div className="marq">
            <div>
              {[...CLIENTS, ...CLIENTS].map((c, i) => (
                <span key={i} aria-hidden={i >= CLIENTS.length || undefined}>
                  {c}
                </span>
              ))}
            </div>
          </div>
        </section>

        <section id="cases" style={{ paddingTop: 60 }}>
          <CasesCarousel cases={CASES} />
        </section>

        <section className="light" id="approach">
          <div className="wrap">
            <h2 className="cap h2">
              Мы знаем,
              <br />
              чего вы хотите&nbsp;]
            </h2>
            <div className="know">
              <div className="list">
                {TRAITS.map(([h, p]) => (
                  <div className="it" key={h}>
                    <h3>{h}</h3>
                    <p>{p}</p>
                  </div>
                ))}
              </div>
              <div className="slog">
                <small>И самое важное</small>
                <p className="cap">Смотрим не на клики, а на клиентов</p>
                <a className="btn" href="#contact" style={{ alignSelf: "flex-start" }}>
                  Прокачать бизнес
                </a>
              </div>
            </div>
          </div>
        </section>

        <section id="services">
          <div className="wrap">
            <h2 className="cap h2">
              Решение <em>ваших задач</em>
            </h2>
            <p className="lead">Закрываем трафик целиком: от стратегии и посадочной до аналитики и отчётов.</p>
            <div className="svc">
              {SERVICES.map(([h, p], i) => (
                <div className="row" key={h}>
                  <span className="n">{String(i + 1).padStart(2, "0")}</span>
                  <h3>{h}</h3>
                  <p>{p}</p>
                  <a className="btn" href="#contact">
                    Обсудить ↘
                  </a>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section style={{ paddingTop: 20 }}>
          <div className="wrap">
            <h2 className="cap h2">
              Опыт, <em>который считается</em>
            </h2>
            <div className="bento">
              <div className="tile">
                <div className="num">
                  10+<small>лет</small>
                </div>
                <p>в digital-маркетинге, Яндекс Директ с 2017 года</p>
              </div>
              <div className="tile">
                <div className="num">
                  14<small>стран</small>
                </div>
                <p>география проектов</p>
              </div>
              <div className="tile wide">
                <p className="tile-h">Где работали</p>
                <div className="geo">
                  {GEO.map((g) => (
                    <span key={g}>{g}</span>
                  ))}
                </div>
              </div>
              <div className="tile wide">
                <p className="tile-h">Ниши</p>
                <div className="geo">
                  {NICHES.map((g) => (
                    <span key={g}>{g}</span>
                  ))}
                </div>
              </div>
              <div className="tile acc wide">
                <p className="cap">Бесплатный аудит сайта и конкурентов</p>
                <p>SEO, реклама конкурентов в Google и Meta, выдача. Отчёт в PDF.</p>
                <a className="btn dark" href="#audit" style={{ alignSelf: "flex-start" }}>
                  Получить аудит
                </a>
              </div>
            </div>
          </div>
        </section>

        <section style={{ paddingTop: 20 }}>
          <div className="wrap">
            <h2 className="cap h2">
              Этапы <em>работы</em>
            </h2>
            <div className="steps">
              {STEPS.map(([h, p], i) => (
                <div className={i === 2 ? "step on" : "step"} key={h}>
                  <h3>{h}</h3>
                  <p>{p}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="reviews" style={{ paddingTop: 20 }}>
          <div className="wrap">
            <div className="revs">
              <div className="rev intro">
                <h2 className="cap h2">
                  Что говорят <em>клиенты</em>
                </h2>
                <p className="lead">Отзывы клиентов студии.</p>
              </div>
              {REVIEWS.map(([q, n, r]) => (
                <figure className="rev" key={n} style={{ margin: 0 }}>
                  <q>{q}</q>
                  <figcaption className="who">
                    <span className="av">{n[0]}</span>
                    <span>
                      <b>{n}</b>
                      <span>{r}</span>
                    </span>
                  </figcaption>
                </figure>
              ))}
            </div>
          </div>
        </section>

        <section id="audit" style={{ paddingTop: 20 }}>
          <div className="wrap audit">
            <div className="info">
              <p className="cap">Бесплатный digital-аудит</p>
              <ol>
                <li>
                  <div>
                    Оставьте сайт<span>Домен, ниша и город. Этого достаточно, чтобы найти конкурентов.</span>
                  </div>
                </li>
                <li>
                  <div>
                    Мы анализируем<span>Проверяем SEO, находим конкурентов, смотрим их рекламу в Google и Meta.</span>
                  </div>
                </li>
                <li>
                  <div>
                    Забираете отчёт<span>PDF с находками по конкурентам и рекомендациями.</span>
                  </div>
                </li>
              </ol>
            </div>
            <AuditBlockForm />
          </div>
        </section>

        <section style={{ paddingTop: 20 }}>
          <div className="wrap">
            <h2 className="cap h2" style={{ textAlign: "center" }}>
              Вопросы <em>до старта</em>
            </h2>
            <div className="faq">
              {FAQ.map(([q, a]) => (
                <details key={q}>
                  <summary>{q}</summary>
                  <p>{a}</p>
                </details>
              ))}
            </div>
          </div>
        </section>
      </main>
      <Footer />
    </div>
  );
}
