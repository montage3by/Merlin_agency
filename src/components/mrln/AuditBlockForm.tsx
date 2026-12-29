"use client";

import { useState, type FormEvent } from "react";

type Status = "idle" | "loading" | "done" | "error";

export function AuditBlockForm() {
  const [status, setStatus] = useState<Status>("idle");
  const [error, setError] = useState("");
  const [saved, setSaved] = useState(false);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const data = new FormData(e.currentTarget);
    const domain = String(data.get("domain") ?? "").trim();
    setStatus("loading");
    setError("");
    try {
      const res = await fetch("/api/audit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          domain,
          niche: String(data.get("niche") ?? "").trim() || undefined,
          city: String(data.get("city") ?? "").trim() || undefined,
          contactEmail: String(data.get("email") ?? "").trim(),
        }),
      });
      // 400 — форма не прошла проверку, заявка не сохранена; иначе контакт уже записан сервером.
      setSaved(res.status !== 400);
      if (!res.ok) {
        const body = await res.json().catch(() => ({}));
        throw new Error(res.status === 400 ? "Проверьте адрес сайта и email" : (body.error ?? "Не удалось сформировать отчёт"));
      }
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `merlin-audit-${domain}.pdf`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
      setStatus("done");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Не удалось сформировать отчёт");
      setStatus("error");
    }
  }

  return (
    <form onSubmit={onSubmit} noValidate>
      <h3>Получить аудит</h3>
      <label>
        Сайт
        <input id="a-domain" name="domain" inputMode="url" placeholder="example.com" required />
      </label>
      <div className="two">
        <label>
          Ниша
          <input id="a-niche" name="niche" placeholder="Стоматология" />
        </label>
        <label>
          Город
          <input id="a-city" name="city" placeholder="Тбилиси" />
        </label>
      </div>
      <label>
        Email для отчёта
        <input id="a-email" name="email" type="email" placeholder="you@company.com" required />
      </label>
      <button className="btn" type="submit" disabled={status === "loading"}>
        {status === "loading" ? "Собираем отчёт, это до минуты…" : "Получить аудит бесплатно"}
      </button>
      {status === "done" && (
        <p className="ok show" role="status">
          Отчёт скачан. Мы получили вашу заявку и свяжемся, чтобы разобрать находки.
        </p>
      )}
      {status === "error" && (
        <p className="err" role="alert">
          {error}
          {saved ? ". Заявку мы получили, пришлём отчёт вручную." : "."}
        </p>
      )}
    </form>
  );
}
