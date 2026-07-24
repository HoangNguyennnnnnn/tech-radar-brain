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
    // Mặc định quality-max: WiCER ON + 2-phase (extract facts → compile). Tắt: verify/two_phase=false.
    const verify = body.verify !== false;
    const two_phase = body.two_phase !== false;
    const res = await runBridge(
      { cmd: "ingest", vault: v.dir, source, title: body.title || null, verify, two_phase },
      300_000,
    );
    return NextResponse.json(res);
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
