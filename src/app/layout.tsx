import type { Metadata } from "next";
import localFont from "next/font/local";
import { Geist_Mono, Manrope, Oswald } from "next/font/google";
import { SITE_URL } from "@/lib/mrln-content";
import "./globals.css";
import "./mrln.css";

// Шрифты нового дизайна (Merlin Studio): узкий Oswald для заголовков, Manrope для текста.
const oswald = Oswald({ variable: "--font-oswald", subsets: ["latin", "cyrillic"], display: "swap" });
const manrope = Manrope({ variable: "--font-manrope", subsets: ["latin", "cyrillic"], display: "swap" });

const stolzl = localFont({
  variable: "--font-stolzl",
  src: [
    { path: "../fonts/stolzl/stolzl_thin.otf", weight: "100", style: "normal" },
    { path: "../fonts/stolzl/stolzl_light.otf", weight: "300", style: "normal" },
    { path: "../fonts/stolzl/stolzl_book.otf", weight: "350", style: "normal" },
    { path: "../fonts/stolzl/stolzl_regular.otf", weight: "400", style: "normal" },
    { path: "../fonts/stolzl/stolzl_medium.otf", weight: "500", style: "normal" },
    { path: "../fonts/stolzl/stolzl_bold.otf", weight: "700", style: "normal" },
  ],
  display: "swap",
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: "Бесплатный digital-аудит от Merlin Studio",
    template: "%s · Merlin Studio",
  },
  description:
    "Автоматический аудит сайта и конкурентов: SEO, контекстная и таргетированная реклама. Готовый отчёт с рекомендациями за пару минут.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html
      lang="ru"
      className={`${stolzl.variable} ${geistMono.variable} ${oswald.variable} ${manrope.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col bg-background text-foreground">
        {children}
      </body>
    </html>
  );
}
