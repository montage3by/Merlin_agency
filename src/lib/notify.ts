// Доставка заявок с сайта.
// 1. Каждая заявка пишется в лог одной строкой JSON (видно в логах Railway), чтобы не потерялась.
// 2. Если заданы TELEGRAM_BOT_TOKEN и TELEGRAM_CHAT_ID, заявка дублируется сообщением в Telegram.

export type LeadKind = "lead" | "audit";

const LABELS: Record<string, string> = {
  name: "Имя",
  contact: "Контакт",
  way: "Способ связи",
  task: "Задача",
  domain: "Сайт",
  businessName: "Компания",
  niche: "Ниша",
  city: "Город",
  contactName: "Имя",
  contactEmail: "Email",
};

function formatMessage(kind: LeadKind, fields: Record<string, string | undefined>) {
  const title = kind === "audit" ? "Новая заявка на аудит" : "Новая заявка с сайта";
  const lines = Object.entries(fields)
    .filter(([, v]) => v && v.trim())
    .map(([k, v]) => `${LABELS[k] ?? k}: ${v}`);
  return [title, ...lines].join("\n");
}

export async function notifyLead(kind: LeadKind, fields: Record<string, string | undefined>) {
  console.log(JSON.stringify({ event: "lead", kind, at: new Date().toISOString(), ...fields }));

  const token = process.env.TELEGRAM_BOT_TOKEN;
  const chatId = process.env.TELEGRAM_CHAT_ID;
  if (!token || !chatId) return { telegram: false };

  try {
    const res = await fetch(`https://api.telegram.org/bot${token}/sendMessage`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ chat_id: chatId, text: formatMessage(kind, fields) }),
      signal: AbortSignal.timeout(5000),
    });
    if (!res.ok) console.error("Telegram notify failed", res.status, await res.text().catch(() => ""));
    return { telegram: res.ok };
  } catch (error) {
    console.error("Telegram notify error", error);
    return { telegram: false };
  }
}
