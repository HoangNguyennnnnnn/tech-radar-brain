import { NextResponse } from "next/server";
import { execFile } from "node:child_process";
import { REPO_ROOT } from "@/lib/config";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

// Chạy 1 lệnh git trong REPO_ROOT, trả {code,out,err} (không throw để tự xử lý luồng).
function git(args: string[]): Promise<{ code: number; out: string; err: string }> {
  return new Promise((resolve) => {
    execFile("git", args, { cwd: REPO_ROOT, maxBuffer: 20 * 1024 * 1024 }, (e, stdout, stderr) => {
      const code = e ? ((e as unknown as { code?: number }).code ?? 1) : 0;
      resolve({ code, out: stdout || "", err: stderr || "" });
    });
  });
}

// ĐỒNG BỘ (nút Commit+Push trên web): add → commit (nếu có đổi) → pull --rebase --autostash →
// push. Kết hợp .gitattributes union + .gitignore state → không conflict; nếu vẫn vướng thì abort
// sạch và báo để xử lý tay (không để repo kẹt giữa rebase).
export async function POST() {
  try {
    await git(["add", "-A"]);
    const staged = await git(["diff", "--cached", "--quiet"]); // code≠0 ⇒ CÓ thay đổi để commit
    let committed = false;
    if (staged.code !== 0) {
      const stamp = new Date().toISOString().slice(0, 16).replace("T", " ");
      const c = await git(["commit", "-m", `web sync ${stamp}`]);
      committed = c.code === 0;
    }
    const pull = await git(["pull", "--rebase", "--autostash", "origin", "master"]);
    if (pull.code !== 0) {
      await git(["rebase", "--abort"]); // giữ repo sạch
      return NextResponse.json({
        ok: false, committed,
        error: "conflict",
        detail: (pull.err || pull.out).slice(-400),
      });
    }
    const push = await git(["push", "origin", "master"]);
    if (push.code !== 0) {
      return NextResponse.json({
        ok: false, committed, error: "push",
        detail: (push.err || push.out).slice(-400),
      });
    }
    return NextResponse.json({ ok: true, committed, pushed: true });
  } catch (e) {
    return NextResponse.json({ ok: false, error: (e as Error).message }, { status: 500 });
  }
}
