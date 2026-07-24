import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Nạp 1 nguồn raw → LLM tổng hợp thành trang wiki. Chậm (gọi LLM) → timeout rộng.
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const v = resolveVault(body.vault);
  const source = (body.source || "").trim();
  if (!source) return NextResponse.json({ error: "Thiếu 'source'" }, { status: 400 });
  try {
    // verify=true (WiCER dò-ghim-biên-dịch-lại) chống mất fact → tốn thêm 1–2 vòng LLM → timeout rộng hơn.
    const verify = !!body.verify;
    const res = await runBridge(
      { cmd: "ingest", vault: v.dir, source, title: body.title || null, verify },
      verify ? 300_000 : 180_000,
    );
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
