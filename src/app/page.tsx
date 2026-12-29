import type { Metadata } from "next";
import { Landing } from "@/components/mrln/Landing";

export const metadata: Metadata = {
  title: { absolute: "Merlin Studio: performance-маркетинг, контекст, SEO и таргет" },
  description:
    "Строим воронки под ваши KPI: контекстная реклама, SEO, таргет, маркетплейсы и аналитика в одних руках. Проекты в 14 странах, бесплатный аудит сайта и конкурентов.",
  alternates: { canonical: "/" },
};

export default function Page() {
  return <Landing />;
}
