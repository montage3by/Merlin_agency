import type { NextConfig } from "next";
import { LEGACY_REDIRECTS } from "./src/lib/mrln-content";

const nextConfig: NextConfig = {
  // Keep the Chromium-launching packages out of the serverless bundle trace —
  // @sparticuz/chromium ships its own binary and patchright resolves its
  // browser at runtime, not at bundle time.
  serverExternalPackages: ["patchright", "@sparticuz/chromium"],
  // patchright-core reads browsers.json via `fs.readFileSync(path.join(__dirname, ...))`
  // at runtime, which Next's file-tracer can't follow statically — force it in,
  // or the deployed function throws "Cannot find module .../patchright-core/browsers.json".
  outputFileTracingIncludes: {
    "/api/audit": ["./node_modules/patchright-core/browsers.json"],
  },
  redirects() {
    return [
      // Старая страница агентства переехала на главную.
      { source: "/studio", destination: "/", permanent: false },
      // Адреса прошлого сайта на Tilda (mrlnstudio.com), чтобы не терять ссылки и позиции.
      ...LEGACY_REDIRECTS.map(([source, destination]) => ({ source, destination, permanent: true })),
      { source: "/page:id(\\d+).html", destination: "/", permanent: true },
    ];
  },
  // Технические адреса Railway и Vercel не должны попадать в поиск: основной домен mrlnstudio.com.
  headers() {
    return [".*\\.up\\.railway\\.app", ".*\\.vercel\\.app"].map((value) => ({
      source: "/:path*",
      has: [{ type: "host" as const, value }],
      headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }],
    }));
  },
};

export default nextConfig;
