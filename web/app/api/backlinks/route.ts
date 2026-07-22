import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { getBacklinks } from "@/lib/vault";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const sp = req.nextUrl.searchParams;
  const v = resolveVault(sp.get("vault"));
  const title = sp.get("title") || "";
  const backlinks = await getBacklinks(v.dir, v.name, title, { radar: v.key === "radar" });
  return NextResponse.json({ backlinks });
}
