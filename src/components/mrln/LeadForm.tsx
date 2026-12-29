"use client";

import { useState, type FormEvent } from "react";

type Status = "idle" | "sending" | "done" | "error";

export function LeadForm() {
  const [status, setStatus] = useState<Status>("idle");
  const [error, setError] = useState("");

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget;
    const data = new FormData(form);
    setStatus("sending");
    setError("");
    try {
      const res = await fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: String(data.get("name") ?? "") || undefined,
          contact: String(data.get("contact") ?? ""),
          way: String(data.get("way") ?? "") || undefined,
          task: String(data.get("task") ?? "") || undefined,
          page: window.location.pathname,
        }),
      });
      if (!res.ok) {
        const body = await res.json().catch(() => ({}));
        throw new Error(body.error ?? "Не удалось отправить заявку");
      }
      form.reset();
      setStatus("done");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Не удалось отправить заявку");
      setStatus("error");
    }
  }

  return (
    <form onSubmit={onSubmit} noValidate>
      <h3>Обсудим ваш проект</h3>
      <label>
        Имя
        <input id="l-name" name="name" autoComplete="name" placeholder="Как к вам обращаться" />
      </label>
      <label>
        Телефон или email
        <input id="l-contact" name="contact" placeholder="+995 … или you@company.com" required />
      </label>
      <label>
        Удобный способ связи
        <select id="l-way" name="way" defaultValue="Telegram">
          <option>Telegram</option>
          <option>WhatsApp</option>
          <option>Телефон</option>
          <option>Email</option>
        </select>
      </label>
      <label>
        Пара слов о задаче
        <textarea id="l-task" name="task" placeholder="Ниша, гео, что хотите улучшить" />
      </label>
      <button className="btn" type="submit" disabled={status === "sending"}>
        {status === "sending" ? "Отправляем…" : "Отправить заявку"}
      </button>
      {status === "done" && (
        <p className="ok show" role="status">
          Спасибо! Заявка у нас, свяжемся в ближайшее время.
        </p>
      )}
      {status === "error" && (
        <p className="err" role="alert">
          {error}. Напишите нам в Telegram @ikaINT.
        </p>
      )}
    </form>
  );
}
