import path from "node:path";

// web/ nằm trong <repo>/web → repo root = thư mục cha của cwd (cwd = web khi chạy `next dev`).
export const REPO_ROOT = process.env.SB_REPO_ROOT || path.resolve(process.cwd(), "..");

export const VAULTS = {
  personal: { dir: path.join(REPO_ROOT, "vault"), name: "vault", label: "Cá nhân" },
  radar: { dir: path.join(REPO_ROOT, "radar-vault"), name: "radar-vault", label: "Radar" },
} as const;

export type VaultKey = keyof typeof VAULTS;

export function resolveVault(key?: string | null): { key: VaultKey; dir: string; name: string } {
  const k: VaultKey = key === "radar" ? "radar" : "personal";
  return { key: k, dir: VAULTS[k].dir, name: VAULTS[k].name };
}

// uv.exe: cho override qua SB_UV_PATH; mặc định bản Python310 đã biết tồn tại trên máy này.
export const UV_PATH =
  process.env.SB_UV_PATH ||
  "C:/Users/admin/AppData/Local/Programs/Python/Python310/Scripts/uv.exe";

// Quality-max: Flash ĐẦY ĐỦ (không -lite). Mỗi model = bucket RPD riêng — hết thì FALLBACK.
export const WEB_LLM_MODEL = process.env.SB_WEB_LLM_MODEL || "gemini/gemini-3.6-flash";

// CHEAP/BATCH (radar gom tin — nhiều CALL): PHẢI 500 RPD/ngày (Flash Lite), KHÔNG full Flash
// (20 RPD → radar 429 ngay, đúng lỗi bạn gặp). Quality gom-tin trên Lite là đủ (aggregation).
export const WEB_CHEAP_MODEL = process.env.SB_WEB_CHEAP_MODEL || "gemini/gemini-3.1-flash-lite";

// Ingest/consolidate/answer sâu: Flash MẠNH NHẤT (nạp thưa nên 20 RPD ok, fallback tự xuống).
export const WEB_COMPILE_MODEL = process.env.SB_WEB_COMPILE_MODEL || "gemini/gemini-3.6-flash";

// Fallback MẠNH→YẾU (đã bỏ ID chết gemini-2.5-flash-lite=404 + sửa thứ tự): full Flash mới→cũ,
// kết bằng Lite 500 RPD (LUÔN còn quota). Mỗi model xoay 2 key trước khi hạ cấp (llm._attempts).
export const WEB_LLM_FALLBACK =
  process.env.SB_LLM_FALLBACK ||
  "gemini/gemini-3.5-flash,gemini/gemini-3-flash-preview,gemini/gemini-2.5-flash," +
    "gemini/gemini-3.5-flash-lite,gemini/gemini-3.1-flash-lite";

/** Cross-encoder re-rank mặc định ON (chất lượng). Tắt: SB_RERANKER=0. */
export const WEB_RERANKER = process.env.SB_RERANKER ?? "1";
