import { NextRequest, NextResponse } from "next/server";
import { resolveVault, WEB_RERANKER } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const sp = req.nextUrl.searchParams;
  const v = resolveVault(sp.get("vault"));
  const q = (sp.get("q") || "").trim();
  if (!q) return NextResponse.json({ results: [] });
  try {
    const rerank = WEB_RERANKER !== "0";
    const res = await runBridge({ cmd: "search", vault: v.dir, query: q, k: 8, rerank }, 60_000);
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
