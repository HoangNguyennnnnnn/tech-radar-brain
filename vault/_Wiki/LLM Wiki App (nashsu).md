---
source_count: 3
sources:
- 00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md
- '[[2026-06-21_httpsrawgithubusercontentcomnashsullm_wi|2026-06-21 httpsrawgithubusercontentcomnashsullm
  wi]]'
- '[[2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr|2026-06-20 GitHub - nashsullm
  wiki LLM Wiki is a cr]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

**LLM Wiki App (nashsu)** là một ứng dụng Desktop đa nền tảng (macOS, Windows, Linux) mã nguồn mở, hiện thực hóa và mở rộng lý thuyết từ [[LLM Wiki Pattern by Andrej Karpathy]]. 

Ứng dụng này tự động hóa việc đọc tài liệu nguồn thô để xây dựng và duy trì một cơ sở tri thức có cấu trúc liên kết chặt chẽ. Khác với phương pháp [[Retrieval Augmented Generation]] truyền thống (luôn tìm kiếm và trả lời từ đầu mỗi lần truy vấn), ứng dụng này thực hiện biên dịch tri thức tăng dần thông qua LLM.

## Kiến trúc & Triết lý Cốt lõi
Ứng dụng giữ lại nền tảng cốt lõi từ [[LLM Wiki Pattern by Andrej Karpathy]], bao gồm:
- **Kiến trúc 3 lớp**: Raw Sources (immutable) → Wiki (LLM-generated) → Schema (rules & config).
- **3 thao tác chính**: Ingest, Query, và Lint.
- **index.md** làm danh mục nội dung và điểm vào điều hướng cho LLM.
- **log.md** là bản ghi thao tác theo trình tự thời gian với định dạng phân tích được.
- **Cú pháp wikilink** cho các tham chiếu chéo.
- **YAML frontmatter** trên mọi trang wiki.
- **Khả năng tương thích Obsidian** — thư mục wiki hoạt động như một vault Obsidian.
- **Con người giám sát, LLM duy trì** — sự phân chia vai trò cơ bản.

---

## Điểm cải tiến & Thay đổi so với Bản gốc
Dự án phát triển từ bản thiết kế CLI trừu tượng thành ứng dụng desktop hoàn chỉnh:

### 1. [[Purpose.md — Linh hồn của Wiki|Purpose.md]]
Bổ sung file `purpose.md` (khác với `schema.md` là quy tắc cấu trúc) để định nghĩa mục tiêu, câu hỏi trọng tâm, phạm vi nghiên cứu và luận điểm tiến hóa. LLM đọc file này trong mọi thao tác ingest và query để giữ ngữ cảnh.

### 2. Quy trình nạp tài liệu CoT 2 bước (Two-Step Chain-of-Thought Ingest)
- **Bước 1 (Phân tích)**: LLM đọc nguồn → phân tích cấu trúc (thực thể, khái niệm, tranh luận/mâu thuẫn, kết nối với wiki hiện có, đề xuất cấu trúc).
- **Bước 2 (Tạo)**: LLM tạo file wiki, tóm tắt nguồn với frontmatter `sources[]`, cập nhật `index.md`, `log.md`, `overview.md`, các mục review và search query cho Deep Research.
- **Tối ưu hóa & Tính năng bổ sung**:
  - **SHA256 incremental cache**: Băm nội dung file nguồn trước khi ingest để bỏ qua các file không đổi, tiết kiệm token và thời gian.
  - **Hàng đợi nạp tuần tự (Persistent Ingest Queue)**: Xử lý tuần tự tránh gọi LLM đồng thời, lưu đĩa khôi phục sau khi khởi động lại, tự động thử lại tối đa 3 lần.
  - **Nhập thư mục (Folder import)**: Đệ quy giữ nguyên cấu trúc thư mục, dùng đường dẫn làm gợi ý phân loại cho LLM.
  - **Tự động theo dõi thư mục nguồn (Source folder auto-watch)**: Phát hiện thay đổi ngoài app trong `raw/sources/` để đồng bộ.
  - **Trực quan hóa hàng đợi (Queue visualization)**: Hiển thị thanh tiến trình, trạng thái pending/processing/failed với nút hủy và thử lại.
  - **Tự động embedding**: Tự động nhúng trang mới sau ingest khi bật vector search.
  - **Truy xuất nguồn gốc (Source traceability)**: Mọi trang wiki chứa trường `sources: []` trong YAML frontmatter.
  - **Tự động cập nhật overview.md**: Tái tạo tóm tắt toàn cục sau mỗi lần ingest.
  - **Đảm bảo tóm tắt nguồn (Guaranteed source summary)**: Fallback luôn tạo trang tóm tắt nguồn ngay cả khi LLM bỏ qua.
  - **Tạo nhận biết ngôn ngữ**: Phản hồi theo ngôn ngữ cấu hình của người dùng (Tiếng Anh hoặc Tiếng Trung).
  - **Chế độ xem nguồn lũy tiến (Progressive Sources view)**: Render dần khi cuộn các thư mục nguồn lớn.
  - **Multimodal Image Ingestion**: Trích xuất ảnh nhúng từ PDF, tạo caption thực tế bằng Vision LLM, hiển thị trong kết quả tìm kiếm với lightbox preview và jump-to-source.
  - **Optional MinerU PDF Parsing**: Sử dụng MinerU cloud parsing cho các PDF phức tạp chứa bảng, công thức, bố cục dày đặc (parser nội bộ mặc định).

### 3. [[Knowledge Graph]] & Mô hình độ liên quan 4 tín hiệu
Hệ thống đồ thị tri thức với công cụ đánh giá độ liên quan 4 tín hiệu:
- Tín hiệu "Source overlap" (các trang chia sẻ cùng nguồn thô qua frontmatter `sources[]`) có trọng số cao nhất là x4.0.
- Tín hiệu "Direct link" (các trang liên kết qua `wikilinks`) có trọng số x3.0.
- Tín hiệu "Adamic-Adar" (các trang chia sẻ láng giềng chung) có trọng số x1.5 và "Type affinity" (cùng loại trang) có trọng số x1.0.

*Trực quan hóa đồ thị (sigma.js + graphology + ForceAtlas2):* Màu node theo loại/cộng đồng, kích thước theo số liên kết ($\sqrt{\text{scaling}}$), độ dày cạnh theo trọng số, tương tác hover, điều khiển thu phóng, cache vị trí chống nhảy layout, chú thích chuyển đổi linh hoạt.

### 4. Phát hiện cộng đồng Louvain (Louvain Community Detection)
Sử dụng thuật toán Louvain (`graphology-communities-louvain`):
- Tự động gom cụm theo topology liên kết, độc lập với loại trang.
- Chấm điểm độ gắn kết (cohesion scoring) dựa trên mật độ cạnh nội bộ (cạnh thực tế / cạnh có thể có); cụm có độ gắn kết thấp ($< 0.15$) được đánh dấu cảnh báo.
- Bảng 12 màu phân tách trực quan, chú thích hiển thị nhãn node hàng đầu, số lượng thành viên và độ gắn kết.

### 5. Graph Insights — Kết nối bất ngờ & Điểm mù tri thức
- **Surprising Connections**: Phát hiện mối quan hệ bất ngờ (cạnh liên cộng đồng, liên loại, ngoại vi $\leftrightarrow$ trung tâm) xếp hạng bằng điểm số bất ngờ tổng hợp (có thể ẩn/đã xem xét).
- **Knowledge Gaps**: Phát hiện trang cô lập (bậc $\le 1$), cộng đồng thưa thớt (cohesion $< 0.15$, $\ge 3$ trang), nút cầu nối (nối $3+$ cụm).
- **Tương tác**: Click insight card để highlight node/edge; các điểm mù và nút cầu nối có nút **Deep Research** kích hoạt nghiên cứu tối ưu hóa bằng LLM (đọc `overview.md` và `purpose.md`) với hộp thoại xác nhận chỉnh sửa trước khi chạy.

### 6. Đường ống truy vấn tối ưu (Optimized Query Retrieval Pipeline)
- **Phase 1 (Tokenized Search)**: Tách từ tiếng Anh + lọc stop word, tách bigram CJK, thưởng điểm match tiêu đề ($+10$), tìm kiếm cả `wiki/` và `raw/sources/`.
- **Phase 1.5 (Vector Semantic Search - tùy chọn)**: Embedding qua endpoint tương thích OpenAI `/v1/embeddings`, lưu tại LanceDB (backend Rust) cho ANN retrieval nhanh bằng [[Cosine similarity]], kết hợp kết quả tăng cường khớp từ khóa và khám phá mới.
- **Phase 2 (Graph Expansion)**: Dùng kết quả tìm kiếm hàng đầu làm seed node, áp dụng mô hình độ liên quan 4 tín hiệu để tìm trang liên quan, duyệt 2-hop có suy giảm (decay).
- **Phase 3 (Budget Control)**: Cửa sổ ngữ cảnh cấu hình từ 4K $\rightarrow$ 1M token; phân bổ tỷ lệ: 60% trang wiki, 20% lịch sử chat, 5% index, 15% hệ thống; ưu tiên trang theo điểm kết hợp tìm kiếm và đồ thị.
- **Phase 4 (Context Assembly)**: Lắp ráp trang được đánh số kèm nội dung đầy đủ.

### 7. Các tính năng bổ sung khác
- **Giao diện Desktop**: Bố cục 3 cột (Knowledge/File Tree bên trái + Chat ở giữa + Preview bên phải), thanh sidebar biểu tượng, panel hoạt động hiển thị tiến trình ingest file-by-file, lưu trạng thái, mẫu kịch bản (Research, Reading, Personal Growth, Business, General).
- **Async Review System**: LLM tự động gắn cờ nội dung cần con người phán đoán với hành động định sẵn và query tìm kiếm tạo sẵn.
- **Chrome Web Clipper**: Lưu trang web một chạm vào [[Knowledge base]].
- **Local HTTP API + MCP Server + AI Agent Skill**: Tích hợp JSON API tại `127.0.0.1:19828` và MCP server cho tìm kiếm hybrid, đọc file, duyệt đồ thị, rescan nguồn; hỗ trợ cài đặt skill cho Claude Code / Codex bằng lệnh `npx skills add …`.

---

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[2026-06-20 GitHub - lucasastorianllmwiki Open Sourc]]
- [[Awesome LLM Knowledge Bases]]
- [[Compilation Gap]]

## Cập nhật [2026-07-24]

A personal knowledge base that builds itself. LLM reads your documents, builds a structured wiki, and keeps it current. 
 What is this? • Features • Tech Stack • Installation • Credits • License 
 English | 中文 | 日本語 | 한국어

The original mentions wikilinks for cross-references but has no graph analysis. We built a full knowledge graph visualization and relevance engine : 
 4-Signal Relevance Model: 
 Signal Weight Description Direct link ×3.0 Pages linked via wikilinks Source overlap ×4.0 Pages sharing the same raw source (via frontmatter sources[] ) Adamic-Adar ×1.5 Pages sharing common neighbors (weighted by neighbor degree) Type affinity ×1.0 Bonus for same page type (entity↔entity, concept↔concept) Graph Visualization (sigma.js + graphology + ForceAtlas2): 
 Node colors by page type or community, sizes scaled by link count (√ scaling) 
 Edge thickness and color by relevance weight (green=strong, gray=weak) 
 Hover interaction: neighbors stay visible, non-neighbors dim, edges highlight with relevance score label 
 Zoom controls (ZoomIn, ZoomOut, Fit-to-screen) 
 Position caching prevents layout jumps when data updates 
 Legend switches between type counts and community info based on coloring mode 
 5. Louvain Community Detection

Phase 2: Graph Expansion
 - Top search results used as seed nodes
 - 4-signal relevance model finds related pages
 - 2-hop traversal with decay for deeper connections

Phase 3: Budget Control
 - Configurable context window: 4K → 1M tokens
 - Proportional allocation: 60% wiki pages, 20% chat history, 5% index, 15% system
 - Pages prioritized by combined search + graph relevance score

Phase 4: Context Assembly
 - Numbered pages with full content (not just summaries)
 - System prompt includes: purpose.md, language rules, citation format, index.md
 - LLM instructed to cite pages by number: [1], [2], etc. 
 Vector Search is fully optional — disabled by default, enabled in Settings with independent endpoint, API key, and model configuration. When disabled, the pipeline falls back to tokenized search + graph expansion. Benchmark: overall recall improved from 58.2% to 71.4% with vector search enabled. 
 8. Multi-Conversation Chat with Persistence

Not in the original. Full LaTeX math support across all views: 
 KaTeX rendering — inline $...$ and block $$...$$ formulas rendered via remark-math + rehype-katex 
 Milkdown math plugin — preview editor renders math natively via @milkdown/plugin-math 
 Auto-detection — bare \begin{aligned} and other LaTeX environments automatically wrapped with $$ delimiters 
 Unicode fallback — 100+ symbol mappings (α, ∑, →, ≤, etc.) for simple inline notation outside math blocks 
 11. Review System (Async Human-in-the-Loop)

Not in the original. Users can configure how much context the LLM receives: 
 Slider from 4K to 1M tokens — adapts to different LLM capabilities 
 Proportional budget allocation — larger windows get proportionally more wiki content 
 60/20/5/15 split — wiki pages / chat history / index / system prompt 
 17. Cross-Platform Compatibility

Layer Technology Desktop Tauri v2 (Rust backend) Frontend React 19 + TypeScript + Vite UI shadcn/ui + Tailwind CSS v4 Editor Milkdown (ProseMirror-based WYSIWYG) Graph sigma.js + graphology + ForceAtlas2 Search Tokenized search + graph relevance + optional vector (LanceDB) Vector DB LanceDB (Rust, embedded, optional) PDF pdf-extract + optional MinerU cloud parser Office docx-rs + calamine i18n react-i18next State Zustand LLM Streaming fetch (OpenAI, Anthropic, Google, Ollama, Custom) Web Search Tavily, SerpApi, SearXNG JSON API Installation

LLM Wiki ships a built-in local HTTP API at http://127.0.0.1:19828 (token-protected, 127.0.0.1 -only) so external tools — including AI agents like Claude Code , Codex , or any HTTP-capable script — can query your wiki: 
 GET /api/v1/health — server status (no auth) 
 GET /api/v1/projects — list projects 
 GET /api/v1/projects/{id}/files / files/content — read files and content 
 GET /api/v1/projects/{id}/reviews?status=unresolved — export Review tab items for wiki maintenance ( status : unresolved , resolved , or all ; optional type and limit ) 
 POST /api/v1/projects/{id}/search — hybrid retrieval (keyword + vector) returning mode , tokenHits , vectorHits , per-result vectorScore 
 GET /api/v1/projects/{id}/graph — wikilinks graph 
 POST /api/v1/projects/{id}/sources/rescan — trigger a backend rescan 
 Enable the API, generate a token, and choose whether local unauthenticated access is allowed in Settings → API + MCP . 
 For MCP-compatible clients, LLM Wiki also includes a local MCP server in mcp-server/ . After building it with npm run mcp:build , Settings → API + MCP shows a copyable MCP client configuration with the correct local path for your machine. The MCP tools call the same API surface, so agent clients can list projects, read files, export unresolved Review items, run hybrid search, inspect the graph, and trigger source rescans without custom HTTP glue code. 
 Plug your AI agent in with one command

Activity 
 Stars 
 12.2k stars 
 Watchers 
 51 watching 
 Forks 
 1.5k forks 
 Report repository

Releases 42 
 LLM Wiki v0.4.25 Latest 
 Jun 18, 2026

TypeScript 81.2% 
 Rust 13.8% 
 JavaScript 4.4% 
 Other 0.6%

# LLM Wiki 
 A personal knowledge base that builds itself. LLM reads your documents, builds a structured wiki, and keeps it current. 
 What is this? • Features • Tech Stack • Installation • Credits • License 
 English | 中文 | 日本語 | 한국어 
 --- 
 ## Features

This project is based on [Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — a methodology for building personal knowledge bases using LLMs. We implemented the core ideas as a full desktop application with significant enhancements. 
 ## Credits

The foundational methodology comes from **Andrej Karpathy**'s [llm-wiki.md](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), which describes the pattern of using LLMs to incrementally build and maintain a personal wiki. The original document is an abstract design pattern; this project is a concrete implementation with substantial extensions.

**4-Signal Relevance Model:**
| Signal | Weight | Description |
|--------|--------|-------------|
| Direct link | ×3.0 | Pages linked via `wikilinks` |
| Source overlap | ×4.0 | Pages sharing the same raw source (via frontmatter `sources[]`) |
| Adamic-Adar | ×1.5 | Pages sharing common neighbors (weighted by neighbor degree) |
| Type affinity | ×1.0 | Bonus for same page type (entity↔entity, concept↔concept) |

**Knowledge Gaps:**
- **Isolated pages** (degree ≤ 1) — pages with few or no connections to the rest of the wiki
- **Sparse communities** (cohesion < 0.15, ≥ 3 pages) — knowledge areas with weak internal cross-references
- **Bridge nodes** (connecting 3+ clusters) — critical junction pages that hold multiple knowledge areas together

Phase 2: Graph Expansion
 - Top search results used as seed nodes
 - 4-signal relevance model finds related pages
 - 2-hop traversal with decay for deeper connections

Phase 3: Budget Control
 - Configurable context window: 4K → 1M tokens
 - Proportional allocation: 60% wiki pages, 20% chat history, 5% index, 15% system
 - Pages prioritized by combined search + graph relevance score

Phase 4: Context Assembly
 - Numbered pages with full content (not just summaries)
 - System prompt includes: purpose.md, language rules, citation format, index.md
 - LLM instructed to cite pages by number: [1], [2], etc.
```

- **KaTeX rendering** — inline `$...$` and block `$$...$$` formulas rendered via remark-math + rehype-katex
- **Milkdown math plugin** — preview editor renders math natively via @milkdown/plugin-math
- **Auto-detection** — bare `\begin{aligned}` and other LaTeX environments automatically wrapped with `$$` delimiters
- **Unicode fallback** — 100+ symbol mappings (α, ∑, →, ≤, etc.) for simple inline notation outside math blocks

| Format | Method |
|--------|--------|
| PDF | Built-in pdf-extract (Rust) with file caching; optional MinerU cloud parsing for tables, formulas, and complex layouts |
| DOCX | docx-rs — headings, bold/italic, lists, tables → structured Markdown |
| PPTX | ZIP + XML — slide-by-slide extraction with heading/list structure |
| XLSX/XLS/ODS | calamine — proper cell types, multi-sheet support, Markdown tables |
| Images | Native preview (png, jpg, gif, webp, svg, etc.) |
| Video/Audio | Built-in player |
| Web clips | Readability.js + Turndown.js → clean Markdown |

- **Slider from 4K to 1M tokens** — adapts to different LLM capabilities
- **Proportional budget allocation** — larger windows get proportionally more wiki content
- **60/20/5/15 split** — wiki pages / chat history / index / system prompt

| Layer | Technology |
|-------|-----------|
| Desktop | Tauri v2 (Rust backend) |
| Frontend | React 19 + TypeScript + Vite |
| UI | shadcn/ui + Tailwind CSS v4 |
| Editor | Milkdown (ProseMirror-based WYSIWYG) |
| Graph | sigma.js + graphology + ForceAtlas2 |
| Search | Tokenized search + graph relevance + optional vector (LanceDB) |
| Vector DB | LanceDB (Rust, embedded, optional) |
| PDF | pdf-extract + optional MinerU cloud parser |
| Office | docx-rs + calamine |
| i18n | react-i18next |
| State | Zustand |
| LLM | Streaming fetch (OpenAI, Anthropic, Google, Ollama, Custom) |
| Web Search | Tavily, SerpApi, SearXNG JSON API |

1. Open `chrome://extensions`
2. Enable "Developer mode"
3. Click "Load unpacked"
4. Select the `extension/` directory

1. Launch the app → Create a new project (choose a template)
2. Go to **Settings** → Configure your LLM provider (API key + model)
3. Optional: configure **Web Search** providers and source folder auto-watch in Settings
4. Go to **Sources** → Import documents (PDF, DOCX, MD, etc.)
5. Watch the **Activity Panel** — LLM automatically builds wiki pages
6. Use **Chat** to query your knowledge base
7. Browse the **Knowledge Graph** to see connections
8. Check **Review** for items needing your attention
9. Run **Lint** periodically to maintain wiki health

LLM Wiki ships a built-in local HTTP API at `http://127.0.0.1:19828` (token-protected, `127.0.0.1`-only) so external tools — including AI agents like **Claude Code**, **Codex**, or any HTTP-capable script — can query your wiki:

- `GET /api/v1/health` — server status (no auth)
- `GET /api/v1/projects` — list projects
- `GET /api/v1/projects/{id}/files` / `files/content` — read files and content
- `GET /api/v1/projects/{id}/reviews?status=unresolved` — export Review tab items for wiki maintenance (`status`: `unresolved`, `resolved`, or `all`; optional `type` and `limit`)
- `POST /api/v1/projects/{id}/search` — **hybrid** retrieval (keyword + vector) returning `mode`, `tokenHits`, `vectorHits`, per-result `vectorScore`
- `GET /api/v1/projects/{id}/graph` — wikilinks graph
- `POST /api/v1/projects/{id}/sources/rescan` — trigger a backend rescan