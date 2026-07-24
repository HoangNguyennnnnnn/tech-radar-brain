import type { SVGProps } from "react";

const base = (p: SVGProps<SVGSVGElement>) => ({
  width: 18, height: 18, viewBox: "0 0 24 24", fill: "none",
  stroke: "currentColor", strokeWidth: 1.8, strokeLinecap: "round" as const,
  strokeLinejoin: "round" as const, ...p,
});

export const Icon = {
  ask: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" /></svg>
  ),
  add: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M12 5v14M5 12h14" /></svg>
  ),
  ingest: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z" /><path d="M14 3v6h6" /><path d="M12 18v-6M9 15l3 3 3-3" /></svg>
  ),
  sync: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M21 2v6h-6" /><path d="M3 12a9 9 0 0 1 15-6.7L21 8" /><path d="M3 22v-6h6" /><path d="M21 12a9 9 0 0 1-15 6.7L3 16" /></svg>
  ),
  browse: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20" /><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z" /></svg>
  ),
  radar: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M12 2a10 10 0 1 0 10 10" /><path d="M12 8a4 4 0 1 0 4 4" /><path d="M12 12 22 2" /></svg>
  ),
  status: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M3 12h4l3 8 4-16 3 8h4" /></svg>
  ),
  tools: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6" /></svg>
  ),
  obsidian: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M12 3 5 9v7l7 5 7-5V9z" /><path d="M12 3v18" /></svg>
  ),
  sun: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" /></svg>
  ),
  moon: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" /></svg>
  ),
  edit: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5z" /></svg>
  ),
  external: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" /></svg>
  ),
  back: (p: SVGProps<SVGSVGElement>) => (
    <svg {...base(p)}><path d="M19 12H5M12 19l-7-7 7-7" /></svg>
  ),
};
