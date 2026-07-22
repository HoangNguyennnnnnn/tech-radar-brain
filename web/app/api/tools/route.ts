import { NextRequest, NextResponse } from "next/server";
import { runCli } from "@/lib/cli";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const ACTIONS: Record<
  string,
  { args: string[]; vault?: "personal" | "radar"; llm?: boolean; label: string }
> = {
  crawl: { args: ["radar", "crawl", "--days", "7"], vault: "radar", label: "Crawl tin mới" },
  "prune-links": {
    args: ["radar", "prune-links", "--apply"], vault: "radar", label: "Dọn link sai",
  },
  concepts: {
    args: ["radar", "concepts", "--apply", "--cap", "6"], vault: "radar", llm: true,
    label: "Xây concept",
  },
};

export async function POST(req: NextRequest) {
  const { action } = await req.json().catch(() => ({}));
  const a = ACTIONS[action as string];
  if (!a) return NextResponse.json({ error: "action không hợp lệ" }, { status: 400 });

  const res = await runCli(a.args, { vault: a.vault, llm: a.llm }, 300_000);
  const clean = res.output.replace(/\[[0-9;]*m/g, "").trim(); // bỏ ANSI của Rich
  const tail = clean.split("\n").slice(-10).join("\n");
  return NextResponse.json({ ok: res.ok, label: a.label, output: tail });
}
