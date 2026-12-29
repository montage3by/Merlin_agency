import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { CaseView } from "@/components/mrln/CaseView";
import { CASES } from "@/lib/mrln-content";

export function generateStaticParams() {
  return CASES.map((c) => ({ slug: c.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: PageProps<"/cases/[slug]">): Promise<Metadata> {
  const { slug } = await params;
  const c = CASES.find((x) => x.slug === slug);
  if (!c) return {};
  return {
    title: `${c.client}: ${c.big} ${c.lbl}`,
    description: `${c.tag}. ${c.task}`,
    alternates: { canonical: `/cases/${c.slug}` },
  };
}

export default async function CasePage({ params }: PageProps<"/cases/[slug]">) {
  const { slug } = await params;
  const c = CASES.find((x) => x.slug === slug);
  if (!c) notFound();
  return <CaseView c={c} />;
}
