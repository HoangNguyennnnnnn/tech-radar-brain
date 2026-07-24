import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { listPages } from "@/lib/vault";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET() {
  const v = resolveVault("radar");
  const topics = await listPages(v.dir, { radar: true });
  return NextResponse.json({ count: topics.length, topics });
}

// CẬP NHẬT RADAR = 2 bước: (1) crawl hút tin mới về 00_Inbox, (2) notes = LLM GOM tin thô
// thành trang chủ đề. Phải có bước (2) thì raw mới thành trang wiki — nếu chỉ crawl thì Inbox
// phình mà trang không tăng. Chạy tuần tự, trả kết quả gộp cho UI hiện.
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault("radar");
  const days = Number(body.days) || 7;
  const skipCrawl = !!body.notesOnly; // cho phép chỉ 'gom lại' (không hút tin mới)
  const action = body.action || "update";

  // TẠM DỪNG / BẬT LẠI / TRẠNG THÁI radar (tiết kiệm token) — không gọi LLM.
  if (action === "status" || action === "pause" || action === "resume") {
    try {
      const payload: Record<string, unknown> = { cmd: "radar_pause", vault: v.dir };
      if (action !== "status") payload.set = action === "pause";
      const r = await runBridge(payload, 15_000);
      return NextResponse.json({ ok: !r.error, paused: !!r.paused, error: r.error });
    } catch (e) {
      return NextResponse.json({ ok: false, error: (e as Error).message });
    }
  }

  // Cập nhật khi ĐANG TẠM DỪNG → từ chối (khỏi tốn token); UI phải bật lại trước.
  try {
    const st = await runBridge({ cmd: "radar_pause", vault: v.dir }, 15_000);
    if (st.paused) return NextResponse.json({ ok: false, paused: true, error: "paused" });
  } catch {
    /* không chặn được thì cứ chạy */
  }

  try {
    let newItems = 0;
    let crawlErr: string | undefined;
    if (!skipCrawl) {
      const crawl = await runBridge({ cmd: "crawl", vault: v.dir, days }, 150_000);
      newItems = (crawl.new_items as number) ?? 0;
      crawlErr = crawl.error as string | undefined;
    }
    // notes gọi LLM theo lô → timeout rộng.
    const notes = await runBridge({ cmd: "radar_notes", vault: v.dir, limit: 40 }, 300_000);
    return NextResponse.json({
      ok: !crawlErr && !notes.error,
      newItems,
      notes: (notes.notes as number) ?? 0,
      updated: (notes.updated as number) ?? 0,
      archived: (notes.archived as number) ?? 0,
      titles: (notes.titles as string[]) ?? [],
      error: crawlErr || (notes.error as string | undefined),
    });
  } catch (e) {
    return NextResponse.json({ ok: false, error: (e as Error).message }, { status: 500 });
  }
}
