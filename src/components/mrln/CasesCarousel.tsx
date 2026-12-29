"use client";

import Link from "next/link";
import { useRef, type KeyboardEvent } from "react";
import type { MrlnCase } from "@/lib/mrln-content";

export function CasesCarousel({ cases }: { cases: MrlnCase[] }) {
  const track = useRef<HTMLDivElement>(null);

  const step = () => (track.current?.querySelector(".case")?.getBoundingClientRect().width ?? 340) + 18;
  const scroll = (dir: number) => track.current?.scrollBy({ left: dir * step(), behavior: "smooth" });

  function onKey(e: KeyboardEvent<HTMLDivElement>) {
    if (e.key === "ArrowRight") {
      e.preventDefault();
      scroll(1);
    }
    if (e.key === "ArrowLeft") {
      e.preventDefault();
      scroll(-1);
    }
  }

  return (
    <>
      <div className="wrap cases-head">
        <div>
          <h2 className="cap h2">
            Кейсы <em>в цифрах</em>
          </h2>
          <p className="lead">Ниша, задача, что сделали и что получилось. Цифры из реальных проектов.</p>
        </div>
        <div className="arrows">
          <button type="button" aria-label="Предыдущий кейс" onClick={() => scroll(-1)}>
            ←
          </button>
          <button type="button" aria-label="Следующий кейс" onClick={() => scroll(1)}>
            →
          </button>
        </div>
      </div>
      <div className="track" ref={track} tabIndex={0} aria-label="Кейсы" onKeyDown={onKey}>
        {cases.map((c) => (
          <article key={c.slug} className="case" style={{ ["--tint" as string]: c.tint }}>
            <div className="top">
              <span className="tag">{c.tag}</span>
              <div>
                <div className="big">{c.big}</div>
                <div className="lbl">{c.lbl}</div>
              </div>
            </div>
            <div className="body">
              <h3>{c.client}</h3>
              <h4>Что сделали</h4>
              <ul>
                {c.short.map((s) => (
                  <li key={s}>{s}</li>
                ))}
              </ul>
              <Link className="more" href={`/cases/${c.slug}`}>
                Подробнее →
              </Link>
            </div>
          </article>
        ))}
      </div>
    </>
  );
}
