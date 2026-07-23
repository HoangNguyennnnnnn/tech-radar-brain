import { NextRequest, NextResponse } from "next/server";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Nén hồi quy lượt hội thoại cũ → 1 tóm tắt bền (trí nhớ tầng 2). Không cần vault.
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const turns = (body.turns || "").trim();
  if (!turns) return NextResponse.json({ summary: (body.old || "").trim() });
  try {
    const res = await runBridge(
      { cmd: "summarize", old: body.old || "", turns },
      90_000,
    );
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ summary: (body.old || "").trim(), error: (e as Error).message });
  }
}
