import { NextRequest, NextResponse } from "next/server";
import { runCli } from "@/lib/cli";
import { runBridge } from "@/lib/engine";
import { VAULTS } from "@/lib/config";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Việc cần dữ liệu có cấu trúc (item + link) → qua bridge; việc chỉ cần log → qua CLI.
const CLI: Record<string, { args: string[]; vault?: "personal" | "radar"; llm?: boolean; label: string }> = {
  "prune-links": { args: ["radar", "prune-links", "--apply"], vault: "radar", label: "Dọn link sai" },
  concepts: {
    args: ["radar", "concepts", "--apply", "--cap", "6"], vault: "radar", llm: true,
    label: "Xây concept",
  },
};

export async function POST(req: NextRequest) {
  const { action, vault } = await req.json().catch(() => ({}));

  // Crawl tin → trả danh sách item + link chi tiết (không chỉ 1 dòng đếm).
  if (action === "crawl") {
    try {
      const r = await runBridge({ cmd: "crawl", vault: VAULTS.radar.dir, days: 7 }, 120_000);
      return NextResponse.json({
        ok: !r.error, label: "Crawl tin mới", error: r.error,
        count: r.new_items ?? 0, items: r.items ?? [],
      });
    } catch (e) {
      return NextResponse.json({ ok: false, label: "Crawl tin mới", error: (e as Error).message });
    }
  }

  // Gỡ link gãy (0 LLM) → chạy trên vault đang xem; trả số trang + link đã gỡ.
  if (action === "fix-links") {
    const dir = vault === "radar" ? VAULTS.radar.dir : VAULTS.personal.dir;
    try {
      const r = await runBridge({ cmd: "fix_links", vault: dir, apply: true }, 120_000);
      return NextResponse.json({
        ok: !r.error, pages: r.pages ?? 0, unlinked: r.unlinked ?? 0,
        targets: r.targets ?? [], error: r.error,
      });
    } catch (e) {
      return NextResponse.json({ ok: false, error: (e as Error).message });
    }
  }

  // Nối lại (autolink) → de-orphan trang concept mới; chạy trên vault đang xem.
  if (action === "autolink") {
    const dir = vault === "radar" ? VAULTS.radar.dir : VAULTS.personal.dir;
    try {
      const r = await runBridge({ cmd: "autolink", vault: dir }, 180_000);
      return NextResponse.json({ ok: !r.error, label: "Nối lại", error: r.error, links: r.links ?? 0 });
    } catch (e) {
      return NextResponse.json({ ok: false, label: "Nối lại", error: (e as Error).message });
    }
  }

  const a = CLI[action as string];
  if (!a) return NextResponse.json({ error: "action không hợp lệ" }, { status: 400 });
  const res = await runCli(a.args, { vault: a.vault, llm: a.llm }, 300_000);
  const clean = res.output.replace(/\[[0-9;]*m/g, "").trim();
  const tail = clean.split("\n").slice(-10).join("\n");
  return NextResponse.json({ ok: res.ok, label: a.label, output: tail });
}
