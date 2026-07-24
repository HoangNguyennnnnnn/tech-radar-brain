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

// Chat "Tự động" + radar/probe: Flash đầy đủ bucket khác (vd 2.5) — chất lượng, không Lite.
export const WEB_CHEAP_MODEL = process.env.SB_WEB_CHEAP_MODEL || "gemini/gemini-2.5-flash";

// Ingest/consolidate/answer sâu: Flash mới nhất còn quota.
export const WEB_COMPILE_MODEL = process.env.SB_WEB_COMPILE_MODEL || "gemini/gemini-3.6-flash";

/** Fallback: full Flash còn bucket → Lite (~500) cuối. */
export const WEB_LLM_FALLBACK =
  process.env.SB_LLM_FALLBACK ||
  "gemini/gemini-3.6-flash,gemini/gemini-3-flash-preview,gemini/gemini-2.5-flash," +
    "gemini/gemini-3.5-flash,gemini/gemini-3.5-flash-lite,gemini/gemini-3.1-flash-lite," +
    "gemini/gemini-2.5-flash-lite";

/** Cross-encoder re-rank mặc định ON (chất lượng). Tắt: SB_RERANKER=0. */
export const WEB_RERANKER = process.env.SB_RERANKER ?? "1";
