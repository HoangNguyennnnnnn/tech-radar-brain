import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { readPage } from "@/lib/vault";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const sp = req.nextUrl.searchParams;
  const v = resolveVault(sp.get("vault"));
  const title = sp.get("title") || "";
  if (!title) return NextResponse.json({ error: "Thiếu 'title'" }, { status: 400 });
  const page = await readPage(v.dir, v.name, title);
  return NextResponse.json(page);
}
