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

// Model LLM cho nút "Hỏi" — .env repo để 'antigravity' (chỉ chạy trong IDE) nên web override sang
// gemini. Cần GEMINI_API_KEY trong .env repo. Đổi qua SB_WEB_LLM_MODEL.
export const WEB_LLM_MODEL = process.env.SB_WEB_LLM_MODEL || "gemini/gemini-2.5-flash";

// Model cho việc RẺ/BATCH (chat "Tự động" + radar gom tin): dùng bản RPD CAO — Gemini 3.1 Flash
// Lite = 500 request/ngày (vs 20 của 2.5 Flash). Nút thắt free-tier là SỐ REQUEST/ngày chứ không
// phải token (TPM 250K hiếm khi cạn) → dùng model RPD cao để hết lỗi 'too many requests', nhất là
// radar. Đổi qua SB_WEB_CHEAP_MODEL. (Compile/đa-bước vẫn dùng WEB_LLM_MODEL cho chất lượng.)
export const WEB_CHEAP_MODEL = process.env.SB_WEB_CHEAP_MODEL || "gemini/gemini-3.1-flash-lite";
