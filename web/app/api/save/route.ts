import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Người dùng bấm "Cập nhật wiki" trong editor → ghi body trang _Wiki (giữ frontmatter) / tạo note mới.
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault(body.vault);
  const title = (body.title || "").trim();
  if (!title) return NextResponse.json({ error: "Thiếu 'title'" }, { status: 400 });
  try {
    const res = await runBridge(
      { cmd: "save_body", vault: v.dir, title, body: body.body ?? "" },
      60_000,
    );
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
