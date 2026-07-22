import { NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { listPages } from "@/lib/vault";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET() {
  const v = resolveVault("radar");
  const topics = await listPages(v.dir, { radar: true });
  return NextResponse.json({ count: topics.length, topics });
}
