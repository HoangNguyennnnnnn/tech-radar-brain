import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { listPages } from "@/lib/vault";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const v = resolveVault(req.nextUrl.searchParams.get("vault"));
  const pages = await listPages(v.dir, { radar: v.key === "radar" });
  return NextResponse.json({ vault: v.key, count: pages.length, pages });
}
