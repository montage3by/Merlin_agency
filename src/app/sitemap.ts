import type { MetadataRoute } from "next";
import { CASES, SITE_URL } from "@/lib/mrln-content";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${SITE_URL}/`, changeFrequency: "monthly", priority: 1 },
    { url: `${SITE_URL}/audit`, changeFrequency: "monthly", priority: 0.7 },
    ...CASES.map((c) => ({
      url: `${SITE_URL}/cases/${c.slug}`,
      changeFrequency: "yearly" as const,
      priority: 0.6,
    })),
  ];
}
