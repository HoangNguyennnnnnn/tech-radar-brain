import { spawn } from "node:child_process";
import { REPO_ROOT, UV_PATH, WEB_LLM_MODEL } from "./config";

// stdout của bridge = ĐÚNG 1 dòng JSON; log engine đi stderr. Vẫn phòng thủ: nếu có dòng lạ lọt
// vào stdout (progress bar…), lấy dòng CUỐI parse được thành JSON.
function extractJson(text: string): unknown {
  const trimmed = text.trim();
  try {
    return JSON.parse(trimmed);
  } catch {
    const lines = trimmed.split(/\r?\n/).filter(Boolean);
    for (let i = lines.length - 1; i >= 0; i--) {
      try {
        return JSON.parse(lines[i]);
      } catch {
        /* thử dòng trước */
      }
    }
    throw new Error(`Bridge trả JSON không hợp lệ: ${trimmed.slice(0, 300)}`);
  }
}

/** Spawn cầu nối Python (`secondbrain.web_bridge`), gửi payload JSON qua stdin, nhận JSON. */
export function runBridge(
  payload: Record<string, unknown>,
  timeoutMs = 90_000,
): Promise<Record<string, unknown>> {
  return new Promise((resolve, reject) => {
    const args = [
      "run", "--extra", "ai", "--extra", "pdf", "--directory", REPO_ROOT,
      "python", "-m", "secondbrain.web_bridge",
    ];
    const child = spawn(UV_PATH, args, {
      cwd: REPO_ROOT,
      env: {
        ...process.env,
        SB_LLM_MODEL: WEB_LLM_MODEL,     // override 'antigravity' trong .env cho câu hỏi cần LLM
        SB_LLM_COMPILE: WEB_LLM_MODEL,
        PYTHONIOENCODING: "utf-8",
        PYTHONUTF8: "1",
      },
    });

    let out = "";
    let err = "";
    const timer = setTimeout(() => {
      child.kill();
      reject(new Error("Cầu nối engine quá thời gian (timeout)."));
    }, timeoutMs);

    child.stdout.on("data", (d) => (out += d.toString("utf-8")));
    child.stderr.on("data", (d) => (err += d.toString("utf-8")));
    child.on("error", (e) => {
      clearTimeout(timer);
      reject(new Error(`Không chạy được uv/python: ${e.message}. Kiểm tra SB_UV_PATH.`));
    });
    child.on("close", (code) => {
      clearTimeout(timer);
      if (!out.trim()) {
        reject(new Error(`Cầu nối không trả gì (mã ${code}). ${err.slice(-400)}`));
        return;
      }
      try {
        resolve(extractJson(out) as Record<string, unknown>);
      } catch (e) {
        reject(e as Error);
      }
    });

    child.stdin.write(JSON.stringify(payload));
    child.stdin.end();
  });
}
