# Rà soát vault — 2026-09-18 → 19

> Kết quả "setup lại vault" (sửa + dọn). Mọi thao tác gộp/đổi tên đều **chạy thử trên bản sao vault**
> trước, chỉ áp dụng khi bản sao sạch (gate: 0 link gãy, 0 YAML hỏng). Chạy lại rà soát:
> `sb wiki lint` · `sb wiki gate` · `sb wiki dedupe --threshold 0.88` · `sb wiki repair` ·
> (radar) `$env:SB_VAULT_PATH="radar-vault"; uv run sb radar dedupe`.

## Kết quả

| | Trước | Sau |
|---|---|---|
| Trang (vault + radar-vault) | 1722 | 1682 |
| Link gãy · case-collision · YAML hỏng · deep-link chéo vault gãy | 0 · 0 · — · 1 | 0 · 0 · 0 · 0 |
| `sb validate` (note raw) | 4 lỗi | 0 |
| Concept/entity thiếu `summary` | 373 | 0 |
| Concept/entity thiếu `aliases` (vault cá nhân) | 336 | ~200 |
| Trang còn khối `Type:/Summary:/Aliases:` di sản trong thân | 239 | 0 (chỉ còn trong infobox lẫn key khác) |
| Orphan (vault · radar) | 5 · 6 | 1 · 0 (Deno Desktop — không có trang cha hợp lý) |
| Radar: note raw bị coi "nhạy cảm" oan (loại khỏi truy hồi) | 28 | 0 |
| Radar: stub khái niệm thiếu summary/alias · provenance yếu | 16 · 11 | 2 · 0 (Hugging Face, NVIDIA: tên riêng, không có alias thật) |

## Đã làm

**Frontmatter (chỉ metadata, 0 body đổi):** 371 `summary` sinh theo lô (Gemini flash-lite) · 120 trang nhận
`aliases` lấy từ dòng `Aliases:` mà ingest cũ để trong thân (lọc: bỏ mảnh vỡ, tên của trang khác, alias rơi vào
≥2 trang, alias cosine < 0.60 với tiêu đề) · 7 mẫu QuickAdd + 3 note Daily/Notes + note raw RAGAS đủ
`created/status/confidence` · gỡ 8 alias chung chung gây link sai ("Chính xác cao", "Empirical Results"…).

**Gộp trang trùng — vault cá nhân (11):** LLM Wiki App (lucasastorian) ← trang lỗi tên slug · qmd ← QMD (Local
Search Engine) · LM vs LM ← LM vs LM (Cohen et al.) · Transformer (deep learning) ← Kiến trúc Transformer ·
CLAUDE ← Schema CLAUDE · 4-Signal Relevance Model ← bản mở rộng · Tài liệu Tích hợp Obsidian… ← bản đọc thêm ·
Bandit Learning and Sub-Query Decomposition ← Query Decomposition for RAG… · Bản đồ — Các biến thể RAG SOTA ←
Tổng quan… · LLM Wiki Pattern by Andrej Karpathy ← LLM Wiki và Hệ thống Tri thức Cá nhân · Obsidian Web Clipper
← bản mở rộng. **Giữ riêng:** Generation- vs Training-time correction · NexusFramework vs DynamicRouter · Flow
Matching vs Flow Map Matching.

**Gộp chủ đề trùng — radar-vault (15 cặp):** họ Rust (2), MCP (2), IDE cho AI agent, coding-agent ecosystem (3,
kể cả trang tên lỗi `<Hệ sinh thái AI Agent & Công cụ hỗ trợ>`), tự động hoá công việc, phần mềm doanh nghiệp
nguồn mở, OSINT (2), framework agent (2), bảo mật agent. **Giữ riêng:** hạ tầng/bảo mật vs đánh giá/kiểm thử.

**Sửa dữ liệu sai nghĩa:**
- Trang `CLAUDE` (về tệp CLAUDE.md) hút 32 link lẽ ra chỉ *Claude* (sản phẩm: Opus, Sonnet, Routine, .ai…) →
  đổi tên `CLAUDE.md (tệp quy tắc agent)`; 6 link đúng nghĩa trỏ về đó, còn lại thành chữ thường.
- Trang `HyDE (RAG)` thật ra viết về **HM-RAG** → đổi tên `HM-RAG (Hierarchical Multi-Agent Multimodal RAG)`;
  link duy nhất nói về HyDE thật (Advanced RAG) thành chữ thường.
- Khối rò từ trang Claude Routines nằm lạc trong Corrective RAG → gỡ. 4 trang heading kiểu MediaWiki `== X ==`
  → `## X`.

**Link + orphan:** cascade auto-wikilink thêm 224 link / 126 trang (0 nhập nhằng); 2 orphan được nối (Tolkien
Gateway, Scoring and Regret Optimization Formulas); archive 2 trang không phải tri thức (lịch trình 26/07 —
nhật ký cá nhân; Codex Logging Bug — tin 1 lần).

**Gốc rễ đã sửa trong code (không tái diễn):** `query_context` index-first · `supersede_claim` chèn lịch sử vào
bảng · `merge_pages` bỏ sót link viết khác tên file + mất alias + kéo artifact · `save_note` sort key (đẩy `type:`
khỏi dòng đầu) · `patch_frontmatter` bỏ sót list sát lề · lint báo trang archived là orphan · radar tạo chủ đề
trùng giữa các lô (chủ đề mới giờ vào index ngay) · parser radar giữ `<…>` · gate cho qua YAML hỏng.

**Đợt 2 (2026-09-19) — biến việc dọn tay thành hàm, vault tự sạch mỗi đêm:**
- `sb wiki repair` (0 LLM, idempotent; `nightly.ps1` + `nightly.yml` chạy `--apply` cả 2 vault rồi `gate`): gỡ
  khối `Type/Summary/Aliases` di sản ở 239 trang (Summary giữ thành đoạn văn; 23 trang có link chỉ nằm trong dòng
  bị gỡ → khôi phục ở `## Liên quan`, không trang nào mồ côi thêm); alias trong thân GỘP vào frontmatter ở 17
  trang (8 alias chung chung đã gỡ trước đó ghi vào `_meta/_data/blocklist.txt` để không quay lại); stub radar
  đồng bộ summary/alias an toàn từ trang đầy đủ; danh mục `Bản đồ — Khái niệm nền` (16 stub) → radar 0 orphan.
- Privacy: bỏ giá trị mẫu README (`your-api-key`, `YOUR_X_KEY`, `xxxx`, tên biến env, token bịa dãy) và tên
  FILE chứa "Secret" → 28 tin radar trở lại truy hồi; secret thật vẫn bị chặn (test).
- `merge`/`rename` sửa luôn deep-link `obsidian://` ở vault anh em; gate chặn deep-link gãy (stub
  `Kiến trúc Transformer` từng trỏ vào trang đã gộp → đã trỏ lại `Transformer (deep learning)`).
- `write_page` ghi đè thân không còn xoá `summary`/`review_by`/alias cũ.
- Cascade nối lại 10 link radar (LLM Serving ×5, AI Agent ×3, NVIDIA ×2) sau khi stub có summary.
- Obsidian Web Clipper: template `docs/web-clipper/second-brain.json` + clip mặc định `Clippings/` đều được nạp.

## Còn lại (có lý do)

- **~200 trang thiếu `aliases`**: không có dòng alias nào để lấy; sinh hàng loạt bằng LLM dễ tạo alias chung
  chung → link sai (đã gặp 2 lần ở đợt này). Nên bổ sung dần khi ingest/cập nhật trang.
- **91 chỗ nhắc tên chưa link**: phần còn lại cascade cố ý không nối (cổng ngữ nghĩa / chỉ nối lần nhắc đầu).
- **7 trang write-back `draft`** (Blockchain, Cryptocurrency, DeFi, MediaCrawler, Memcached, Orca (ADE), Sakana
  Fugu) và **7 trang 0 nguồn** (AI Agent, Công nghệ Tạo sinh, Enterprise AI, Học tăng cường, Hồ sơ chủ nhân,
  Multimodal AI, Tấn công mạng sử dụng AI): cần người duyệt / nạp nguồn — không tự sửa nội dung.
- **Radar còn 94 cặp cosine ≥ 0.85** (từ 160), chỉ 2 cặp ≥ 0.90 — gồm cặp hạ tầng vs đánh giá đã cố ý giữ riêng.
  Đa số là "liên quan nhưng khác phạm vi"; nightly từ nay không tạo thêm trùng kiểu cũ. Duyệt thêm bằng
  `sb radar dedupe` khi cần.
