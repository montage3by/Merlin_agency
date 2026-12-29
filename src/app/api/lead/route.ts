import { NextResponse } from "next/server";
import { z } from "zod";
import { notifyLead } from "@/lib/notify";

const schema = z.object({
  name: z.string().trim().max(200).optional(),
  contact: z.string().trim().min(3, "Укажите телефон или email").max(200),
  way: z.enum(["Telegram", "WhatsApp", "Телефон", "Email"]).optional(),
  task: z.string().trim().max(2000).optional(),
  page: z.string().trim().max(300).optional(),
});

export async function POST(request: Request) {
  let body: unknown;
  try {
    body = await request.json();
  } catch {
    return NextResponse.json({ error: "Некорректный запрос" }, { status: 400 });
  }

  const parsed = schema.safeParse(body);
  if (!parsed.success) {
    const message = parsed.error.issues[0]?.message ?? "Проверьте поля формы";
    return NextResponse.json({ error: message }, { status: 400 });
  }

  await notifyLead("lead", parsed.data);
  return NextResponse.json({ ok: true });
}
