# Rà soát vault — 2026-09-18 → 19 (3 đợt)

> Kết quả "setup lại vault" (sửa + dọn). Mọi thao tác gộp/đổi tên đều **chạy thử trên bản sao vault**
> trước, chỉ áp dụng khi bản sao sạch (gate: 0 link gãy, 0 YAML hỏng). Chạy lại rà soát:
> `sb wiki lint` · `sb wiki gate` · `sb wiki dedupe --threshold 0.88` · `sb wiki repair` ·
> (radar) `$env:SB_VAULT_PATH="radar-vault"; uv run sb radar dedupe`.

## Kết quả

| | Trước | Sau |
|---|---|---|
| Trang (vault + radar-vault) | 1722 | 1811 (radar +152 chủ đề nightly 09-12→19, −25 gộp) |
| Link gãy · case-collision · YAML hỏng · deep-link chéo vault gãy | 0 · 0 · — · 1 | 0 · 0 · 0 · 0 |
| `sb validate` (note raw) | 4 lỗi | 0 |
| Concept/entity thiếu `summary` | 373 | 0 |
| Concept/entity chưa rà `aliases` (vault cá nhân) | 336 | 0 (78 trang có alias mới, 116 `[]` = không có tên khác thật) |
| Trang còn khối `Type:/Summary:/Aliases:` di sản trong thân | 239 | 0 (chỉ còn trong infobox lẫn key khác) |
| Orphan (vault · radar) | 5 · 6 | 0 · 0 |
| Radar: note raw bị coi "nhạy cảm" oan (loại khỏi truy hồi) | 28 | 0 |
| Radar: stub khái niệm thiếu summary/alias · provenance yếu | 16 · 11 | 0 · 0 |
| `sb eval qa` recall trang-gold @1 · @3 · @5 | 72.7% · 95.5% · 100% | 81.8% · 95.5% · 100% |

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

**Đợt 3 (2026-09-19) — merge 8 đêm nightly (09-12→09-19) + dọn nốt:**
- Xung đột 27 trang radar: nhận bản nightly rồi PHÁT LẠI `sb radar merge` (union 0-LLM) → không mất nội dung phía
  nào; +11 link trong trang nightly mới redirect về trang giữ. Tin trùng tên khác hoa/thường do CI Linux lưu →
  tin thứ hai thành `…_without_AI_2.md` (sửa gốc: `capture._unique_path`).
- Radar gộp thêm 10 cặp chủ đề trùng (nightly cũ chạy code chưa sửa lỗi trùng giữa các lô) — đã đọc Điểm chính
  từng cặp; giữ riêng 5 cặp khác phạm vi.
- Vault cá nhân gộp 3 cặp: `Retrieval-Augmented Generation` → `Retrieval Augmented Generation` (73 + 30 link, nay
  13 nguồn), 2 trang so sánh nén ngữ cảnh, `Templater Daily Note Date Function` → trang Templater Daily Note.
- `sb wiki repair --aliases` (LLM, duyệt tay): 194 trang chưa rà → 78 có alias, 116 `[]`; bỏ 12 đề xuất sai/chung
  chung ('Heston model' cho HAR, 'Lớp 1/2', 'ANN', 'Tăng cường LLM'…).
- `Hồ sơ chủ nhân (persona)` đổi `type: guide` (tài liệu cơ chế hệ thống, như trang `Tool — …`, không phải tri
  thức từ nguồn); `Deno Desktop` nối từ `LLM Wiki App (nashsu)` (cùng bài toán đóng gói app desktop, Tauri v2).
- Privacy: số thẻ kiểm độ dài theo mạng (SĐT mẫu `5511999999999` bị coi là Mastercard). Crawl dedup từ `source:`
  trong 00_Inbox → CI thôi `git add -f .radar_seen.json` (nguồn conflict mỗi lần pull).

## Còn lại (có lý do)

- **6 trang khái niệm tự sinh 0 nguồn** (AI Agent, Công nghệ Tạo sinh, Enterprise AI, Học tăng cường, Multimodal
  AI, Tấn công mạng sử dụng AI — do `sb radar concepts` viết từ tin radar + kiến thức model) và **7 trang write-back
  `draft`** (Blockchain, Cryptocurrency, DeFi, MediaCrawler, Memcached, Orca (ADE), Sakana Fugu): cần NGƯỜI duyệt /
  nạp nguồn — không tự đổi status hay gắn nguồn sau.
- **Nhắc tên chưa link** (vault 88 · radar 1153): cascade cố ý không nối (cổng ngữ nghĩa / chỉ nối lần nhắc đầu).
- **Radar cặp cosine 0.88–0.94 còn giữ riêng** (hạ tầng vs đánh giá bảo mật agent, tự động hoá lập trình vs công
  việc, hệ sinh thái coding agent vs công cụ bổ trợ, MCP bảo mật vs kỹ năng…): liên quan nhưng khác phạm vi.
