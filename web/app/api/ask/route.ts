import { NextRequest, NextResponse } from "next/server";
import { resolveVault, WEB_RERANKER } from "@/lib/config";
import { runBridge } from "@/lib/engine";
import { renderMarkdown } from "@/lib/markdown";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault(body.vault);
  const question = (body.question || "").trim();
  if (!question) return NextResponse.json({ error: "Thiếu câu hỏi" }, { status: 400 });
  // Quality-max: compile + đa bước + CE rerank mặc định ON (tắt bằng multihop/rerank=false).
  const fast = body.task === "cheap";
  const multihop = body.multihop !== false;
  const rerank = body.rerank !== false && WEB_RERANKER !== "0";
  const model = typeof body.model === "string" ? body.model : "";  // model user chọn (rỗng=mặc định)
  const lang = typeof body.lang === "string" ? body.lang : "";     // vi/en/ja → trả lời đúng thứ tiếng
  try {
    const res = await runBridge(
      {
        cmd: "ask", vault: v.dir, question,
        mode: body.mode || "auto",
        k: fast && !multihop ? 5 : 8,
        task: body.task || "compile",
        history: typeof body.history === "string" ? body.history : "",
        multihop, rerank, model, lang,
      },
      multihop ? 180_000 : 120_000,   // đa bước traverse nhiều trang → nới timeout
    );
    const answerHtml = res.answer ? renderMarkdown(String(res.answer)) : "";
    return NextResponse.json({ ...res, answerHtml });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
