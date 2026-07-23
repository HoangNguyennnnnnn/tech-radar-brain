import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Tạo note thô từ MẪU (action=create) hoặc lưu note đã sửa (action=save) — vùng Daily/Notes.
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault(body.vault);
  try {
    if (body.action === "save") {
      const res = await runBridge(
        { cmd: "save_raw", vault: v.dir, rel: body.rel, body: body.body || "" },
        30_000,
      );
      return NextResponse.json(res);
    }
    if (body.action === "append") {
      const res = await runBridge(
        { cmd: "append_note", vault: v.dir, template: body.template || "research", block: body.block },
        30_000,
      );
      return NextResponse.json(res);
    }
    const res = await runBridge(
      { cmd: "new_note", vault: v.dir, template: body.template || "daily", title: body.title || "" },
      30_000,
    );
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
