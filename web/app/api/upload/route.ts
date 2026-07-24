import os from "node:os";
import path from "node:path";
import fs from "node:fs/promises";
import { NextRequest, NextResponse } from "next/server";
import { resolveVault } from "@/lib/config";
import { runBridge } from "@/lib/engine";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Office/PDF: engine trích text. Text: đọc thẳng UTF-8 rồi bọc note.
const OFFICE = new Set([".docx", ".xlsx", ".pptx", ".pdf"]);
const TEXT = new Set([
  ".md", ".markdown", ".txt", ".text", ".csv", ".tsv", ".json", ".log",
  ".yaml", ".yml", ".rst", ".org", ".html", ".htm", ".xml",
]);
const MAX = 100 * 1024 * 1024; // 100MB — app cục bộ 1 người dùng; nới để nhận PDF/tài liệu lớn

export async function POST(req: NextRequest) {
  const form = await req.formData().catch(() => null);
  const file = form?.get("file");
  const v = resolveVault((form?.get("vault") as string) || "personal");

  if (!(file instanceof File)) {
    return NextResponse.json({ error: "Không có file" }, { status: 400 });
  }
  if (file.size > MAX) {
    return NextResponse.json(
      { error: `File quá lớn (>${Math.round(MAX / 1024 / 1024)}MB)` },
      { status: 400 },
    );
  }

  const ext = path.extname(file.name).toLowerCase();
  const buf = Buffer.from(await file.arrayBuffer());

  try {
    // Office/PDF → ghi vào THƯ MỤC tạm với TÊN GỐC (engine lấy title = tên file) → capture_file.
    if (OFFICE.has(ext)) {
      const dir = await fs.mkdtemp(path.join(os.tmpdir(), "sbupload-"));
      const safeName = file.name.replace(/[/\\]/g, "_");
      const tmp = path.join(dir, safeName);
      await fs.writeFile(tmp, buf);
      try {
        const res = await runBridge({ cmd: "capture_file", vault: v.dir, path: tmp }, 90_000);
        return NextResponse.json(res);
      } finally {
        fs.rm(dir, { recursive: true, force: true }).catch(() => {});
      }
    }

    // File văn bản (kể cả không có đuôi nhưng là text/*) → đọc UTF-8 → bọc note.
    if (TEXT.has(ext) || file.type.startsWith("text/") || ext === "") {
      const text = buf.toString("utf-8");
      const title = file.name.replace(/\.[^.]+$/, "") || file.name;
      const res = await runBridge(
        { cmd: "capture_text", vault: v.dir, filename: file.name, title, text },
        30_000,
      );
      return NextResponse.json(res);
    }

    return NextResponse.json(
      {
        error:
          `Định dạng ${ext || "(không rõ)"} chưa hỗ trợ. Dùng: .docx .xlsx .pptx .pdf ` +
          `hoặc file văn bản (.md .txt .csv .json .yaml .html…). File .doc/.xls/.ppt cũ hãy 'Save As' bản mới.`,
      },
      { status: 400 },
    );
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
