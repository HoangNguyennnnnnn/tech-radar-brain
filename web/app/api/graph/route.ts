import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { buildGraph } from "@/lib/vault";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const v = resolveVault(req.nextUrl.searchParams.get("vault"));
  const g = await buildGraph(v.dir, { radar: v.key === "radar" });
  return NextResponse.json(g);
}
