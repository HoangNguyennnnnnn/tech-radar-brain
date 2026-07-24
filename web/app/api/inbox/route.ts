import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Liệt kê nguồn thô có sẵn trong 00_Inbox → cho UI 'Ingest thử' chọn nạp lại 1 nguồn đã capture.
export async function GET(req: NextRequest) {
  const { searchParams } = new URL(req.url);
  const v = resolveVault(searchParams.get("vault"));
  try {
    const res = await runBridge({ cmd: "inbox_list", vault: v.dir, limit: 300 }, 30_000);
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
