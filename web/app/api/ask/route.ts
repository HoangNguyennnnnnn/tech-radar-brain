import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";
import { renderMarkdown } from "@/lib/markdown";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault(body.vault);
  const question = (body.question || "").trim();
  if (!question) return NextResponse.json({ error: "Thiếu câu hỏi" }, { status: 400 });
  try {
    const res = await runBridge(
      { cmd: "ask", vault: v.dir, question, mode: body.mode || "auto", k: 8 },
      120_000,
    );
    const answerHtml = res.answer ? renderMarkdown(String(res.answer)) : "";
    return NextResponse.json({ ...res, answerHtml });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
