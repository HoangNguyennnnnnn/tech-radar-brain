import { spawn, type ChildProcessWithoutNullStreams } from "node:child_process";
import readline from "node:readline";
import { REPO_ROOT, UV_PATH, WEB_CHEAP_MODEL, WEB_LLM_MODEL } from "./config";

/** WORKER PYTHON THƯỜNG TRỰC.
 *
 * Trước đây mỗi request spawn Python MỚI → trả giá uv-resolve + import litellm + load model
 * embedding (~10–15s) MỖI LẦN — hỏi 1 câu chờ rất lâu. Giờ giữ 1 tiến trình `web_bridge --serve`
 * sống (JSON line qua stdin/stdout, khớp theo id): trả giá khởi động đúng 1 lần, các call sau
 * chỉ tốn việc thật (search ~0.2s, ask = thời gian LLM).
 * Lưu trên globalThis để sống sót HMR của Next dev + dùng chung giữa các route bundle.
 */

interface Pending {
  resolve: (v: Record<string, unknown>) => void;
  reject: (e: Error) => void;
  timer: NodeJS.Timeout;
}

interface Worker {
  child: ChildProcessWithoutNullStreams;
  pending: Map<number, Pending>;
  nextId: number;
}

const G = globalThis as unknown as { __sbWorker?: Worker | null };

function spawnWorker(): Worker {
  const child = spawn(
    UV_PATH,
    // --no-sync: KHÔNG đồng bộ lại deps mỗi lần spawn. Vì sync ghi đè Scripts/*.exe (vd sb-mcp.exe)
    // → nếu MCP server đang chạy giữ file đó, uv lỗi → worker thoát (mã 2). Env đã cài sẵn lúc setup
    // (`uv sync --extra ai --extra pdf`) nên chỉ cần chạy thẳng. Cũng khởi động nhanh hơn.
    ["run", "--no-sync", "--extra", "ai", "--extra", "pdf", "--directory", REPO_ROOT,
     "python", "-m", "secondbrain.web_bridge", "--serve"],
    {
      cwd: REPO_ROOT,
      env: {
        ...process.env,
        SB_LLM_MODEL: WEB_LLM_MODEL,     // override 'antigravity' trong .env (chỉ chạy trong IDE)
        SB_LLM_COMPILE: WEB_LLM_MODEL,   // suy luận nặng (đa-bước/ingest) — Flash-Lite 500 RPD
        SB_LLM_CHEAP: WEB_CHEAP_MODEL,   // chat auto + radar — RPD cao, hết 'too many requests'
        // Ép fallback vào worker (đừng phụ thuộc dotenv cũ còn cache / process cha thiếu).
        // Không gồm gemini-2.5-flash (~20 RPD free — đúng model đã báo 429 "hết token").
        SB_LLM_FALLBACK:
          process.env.SB_LLM_FALLBACK ||
          "gemini/gemini-3.1-flash-lite,gemini/gemini-3.5-flash-lite," +
            "gemini/gemini-2.5-flash-lite,anthropic/claude-haiku-4-5-20251001",
        PYTHONIOENCODING: "utf-8",
        PYTHONUTF8: "1",
      },
    },
  );
  const w: Worker = { child, pending: new Map(), nextId: 1 };

  const rl = readline.createInterface({ input: child.stdout });
  rl.on("line", (line) => {
    let msg: any;
    try {
      msg = JSON.parse(line);
    } catch {
      return; // dòng lạ (progress bar…) → bỏ
    }
    const p = w.pending.get(msg?.id);
    if (p) {
      w.pending.delete(msg.id);
      clearTimeout(p.timer);
      delete msg.id;
      p.resolve(msg);
    }
  });
  child.stderr.on("data", () => {}); // log engine → nuốt (đã có log riêng phía Python)

  const die = (why: string) => {
    for (const [, p] of w.pending) {
      clearTimeout(p.timer);
      p.reject(new Error(`Engine worker ${why}.`));
    }
    w.pending.clear();
    if (G.__sbWorker === w) G.__sbWorker = null; // lần gọi sau tự respawn
  };
  child.on("exit", (code) => die(`thoát (mã ${code})`));
  child.on("error", (e) => die(`không chạy được: ${e.message}`));
  return w;
}

function getWorker(): Worker {
  if (!G.__sbWorker || G.__sbWorker.child.exitCode !== null) G.__sbWorker = spawnWorker();
  return G.__sbWorker;
}

/** Gửi 1 request tới worker thường trực; timeout → giết worker (call treo) để respawn sạch. */
export function runBridge(
  payload: Record<string, unknown>,
  timeoutMs = 90_000,
): Promise<Record<string, unknown>> {
  const w = getWorker();
  const id = w.nextId++;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      w.pending.delete(id);
      reject(new Error("Engine quá thời gian (timeout) — thử lại."));
      try {
        w.child.kill(); // worker có thể kẹt (LLM treo) → giết để lần sau spawn mới
      } catch {
        /* ignore */
      }
    }, timeoutMs);
    w.pending.set(id, { resolve, reject, timer });
    try {
      w.child.stdin.write(JSON.stringify({ id, ...payload }) + "\n");
    } catch (e) {
      clearTimeout(timer);
      w.pending.delete(id);
      reject(e as Error);
    }
  });
}
