import path from "node:path";
import { NextRequest, NextResponse } from "next/server";
import { resolveVault, VAULTS } from "@/lib/config";
import { countMd, INBOX_DIRS, obsidianOpenUrl } from "@/lib/vault";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const sp = req.nextUrl.searchParams;
  const v = resolveVault(sp.get("vault"));
  const wikiCount = await countMd(path.join(v.dir, "_Wiki"));
  const inboxCount = (
    await Promise.all(INBOX_DIRS.map((d) => countMd(path.join(v.dir, d))))
  ).reduce((a, b) => a + b, 0);
  const radarCount = await countMd(path.join(VAULTS.radar.dir, "_Wiki"));

  const base = {
    vault: v.key,
    wikiCount,
    inboxCount,
    radarCount,
    obsidian: obsidianOpenUrl(v.name),
  };

  // ?lint=1 → chạy health-check (chậm hơn, gọi engine). Không đặt → chỉ đếm nhanh.
  if (sp.get("lint")) {
    try {
      const lint = await runBridge({ cmd: "lint", vault: v.dir }, 60_000);
      return NextResponse.json({ ...base, lint });
    } catch (e) {
      return NextResponse.json({ ...base, lintError: (e as Error).message });
    }
  }
  return NextResponse.json(base);
}
