import { spawn } from "node:child_process";
import { REPO_ROOT, UV_PATH, VAULTS, WEB_CHEAP_MODEL, WEB_COMPILE_MODEL, WEB_LLM_MODEL } from "./config";

/** Chạy lệnh `sb …` (CLI engine) qua uv → dùng cho các nút 1-bấm trong tab Công cụ. */
export function runCli(
  args: string[],
  opts: { vault?: "personal" | "radar"; llm?: boolean } = {},
  timeoutMs = 300_000,
): Promise<{ ok: boolean; output: string }> {
  return new Promise((resolve) => {
    const env: NodeJS.ProcessEnv = {
      ...process.env,
      PYTHONUTF8: "1",
      PYTHONIOENCODING: "utf-8",
    };
    if (opts.vault) env.SB_VAULT_PATH = VAULTS[opts.vault].dir;
    if (opts.llm) {
      env.SB_LLM_MODEL = WEB_LLM_MODEL;
      env.SB_LLM_CHEAP = WEB_CHEAP_MODEL;   // batch (concepts…) → model RPD cao, tránh 429
      env.SB_LLM_COMPILE = WEB_COMPILE_MODEL;  // ingest/consolidate → Flash đầy đủ (giữ công thức)
      env.SB_LLM_FALLBACK =
        process.env.SB_LLM_FALLBACK ||
        "gemini/gemini-3.5-flash-lite,gemini/gemini-3.1-flash-lite," +
          "gemini/gemini-2.5-flash-lite";
    }
    // --no-sync: khỏi ghi đè Scripts/*.exe mỗi lần (MCP server giữ file → uv lỗi). Xem engine.ts.
    const full = ["run", "--no-sync", "--extra", "ai", "--extra", "pdf",
                  "--directory", REPO_ROOT, "sb", ...args];
    const child = spawn(UV_PATH, full, { cwd: REPO_ROOT, env });
    let out = "";
    const timer = setTimeout(() => {
      child.kill();
      resolve({ ok: false, output: out + "\n(quá thời gian — timeout)" });
    }, timeoutMs);
    child.stdout.on("data", (d) => (out += d.toString("utf-8")));
    child.stderr.on("data", (d) => (out += d.toString("utf-8")));
    child.on("error", (e) => {
      clearTimeout(timer);
      resolve({ ok: false, output: `Không chạy được: ${e.message}` });
    });
    child.on("close", (code) => {
      clearTimeout(timer);
      resolve({ ok: code === 0, output: out });
    });
  });
}
