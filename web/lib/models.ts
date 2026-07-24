// Model cho user CHỌN ở web (theo TÊN model thật). id rỗng = "Tự động" (backend routing theo task).
// - Gemini: cần GEMINI_API_KEY. ID theo https://ai.google.dev/gemini-api/docs/models (định dạng
//   litellm "gemini/<id>"). Danh sách bám bậc free-tier phổ biến (flash/flash-lite có quota; Pro
//   cần tier cao hơn — chọn vẫn được, thiếu quota thì backend TỰ rơi về fallback, không sập).
// - Claude: cần ANTHROPIC_API_KEY. ID model mới nhất ("anthropic/<id>").
// Thêm/bớt: sửa mảng này. label = tên hiển thị; group để gom nhóm trong dropdown.
export type ModelGroup = "auto" | "gemini" | "claude";
export type ModelOpt = { id: string; label: string; group: ModelGroup };

export const MODELS: ModelOpt[] = [
  { id: "", label: "", group: "auto" }, // "Tự động" — mạnh→yếu tự xuống (label từ i18n)

  // ── Gemini full Flash — MẠNH (chất lượng cao; ~20 lượt/ngày/key → fallback tự hạ khi hết) ──
  { id: "gemini/gemini-3.6-flash", label: "Gemini 3.6 Flash — mạnh nhất (~20/ngày)", group: "gemini" },
  { id: "gemini/gemini-3.5-flash", label: "Gemini 3.5 Flash (~20/ngày)", group: "gemini" },
  { id: "gemini/gemini-3-flash-preview", label: "Gemini 3 Flash (~20/ngày)", group: "gemini" },
  { id: "gemini/gemini-2.5-flash", label: "Gemini 2.5 Flash (~20/ngày)", group: "gemini" },

  // ── Gemini Flash-Lite — nhẹ hơn nhưng 500 lượt/ngày (dùng nhiều không lo hết) ──
  { id: "gemini/gemini-3.5-flash-lite", label: "Gemini 3.5 Flash-Lite (500/ngày)", group: "gemini" },
  { id: "gemini/gemini-3.1-flash-lite", label: "Gemini 3.1 Flash-Lite (500/ngày)", group: "gemini" },

  // ── Claude (cần credit ANTHROPIC_API_KEY) ──
  { id: "anthropic/claude-opus-4-8", label: "Claude Opus 4.8", group: "claude" },
  { id: "anthropic/claude-sonnet-5", label: "Claude Sonnet 5", group: "claude" },
  { id: "anthropic/claude-haiku-4-5-20251001", label: "Claude Haiku 4.5", group: "claude" },
];

/** ID đã GỠ khỏi picker (404 / 0-quota trên tier free) — localStorage còn giữ → reset về "Tự động".
 * Model 20-RPD hợp lệ (3.6/3.5/3/2.5 Flash) KHÔNG nằm đây: bạn chọn được, fallback tự hạ khi hết. */
export const LOW_RPD_MODELS = new Set([
  "gemini/gemini-2.5-flash-lite", // 404 — không phải ID hợp lệ
  "gemini/gemini-3-flash", // 404 (đúng ID là gemini-3-flash-preview)
  "gemini/gemini-2.5-pro", // 0 quota
  "gemini/gemini-3.1-pro", // 0 quota
]);
