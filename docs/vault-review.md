# Rà soát vault — 2026-09-18 → 19 (4 đợt)

> Kết quả "setup lại vault" (sửa + dọn). Mọi thao tác gộp/đổi tên đều **chạy thử trên bản sao vault**
> trước, chỉ áp dụng khi bản sao sạch (gate: 0 link gãy, 0 YAML hỏng). Chạy lại rà soát:
> `sb wiki lint` · `sb wiki gate` · `sb wiki dedupe --threshold 0.88` · `sb wiki repair` ·
> (radar) `$env:SB_VAULT_PATH="radar-vault"; uv run sb radar dedupe`.

## Kết quả

| | Trước | Sau |
|---|---|---|
| Trang (vault + radar-vault) | 1722 | 1812 (radar +152 chủ đề nightly 09-12→19, −25 gộp; +1 MOC) |
| Link gãy · case-collision · YAML hỏng · deep-link chéo vault gãy | 0 · 0 · — · 1 | 0 · 0 · 0 · 0 |
| `sb validate` (note raw) | 4 lỗi | 0 |
| Concept/entity thiếu `summary` | 373 | 0 |
| Concept/entity chưa rà `aliases` (vault cá nhân) | 336 | 0 (78 trang có alias mới, 116 `[]` = không có tên khác thật) |
| Trang còn khối `Type:/Summary:/Aliases:` di sản trong thân | 239 | 0 (chỉ còn trong infobox lẫn key khác) |
| Orphan (vault · radar) | 5 · 6 | 0 · 0 |
| Radar: note raw bị coi "nhạy cảm" oan (loại khỏi truy hồi) | 28 | 0 |
| Radar: stub khái niệm thiếu summary/alias · provenance yếu | 16 · 11 | 0 · 0 |
| `sb eval qa` recall trang-gold @1 · @3 · @5 | 72.7% · 95.5% · 100% (22 câu) | 87.5% · 100% · 100% (40 câu, gồm 18 câu khó) |
| Hạng trang-gold @1 · MRR (40 câu, gồm 18 câu khó) | 80.0% · 0.870 | 95.0% · 0.971 |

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

**Đợt 4 (2026-09-19) — vault dễ query nhất (đo bằng 18 câu golden KHÓ mới + bench công khai):**
- Metadata là đầu vào truy hồi: 105 trang sửa (43 `summary` cho trang `note` tri thức, alias bản dịch/viết tắt duyệt
  tay, 97 trang `sources` đường dẫn → `[[slug|nhãn]]`, 2 trang điều hướng đúng `type`). Alias trùng TIÊU ĐỀ trang khác
  bị gỡ (25 trang radar, 3 chuyển về đúng chủ: WiCER, CAG, Community Detection). Alias bị loại ghi vào blocklist.
- Search: tên + alias + summary vào BM25 và embedding; thưởng "nhắc đủ tên" (longest-match). Hạng trang-gold @1
  80.0% → 95.0%, MRR 0.870 → 0.971 (tách công dữ liệu vs code + A/B HotpotQA/XQuAD/JSQuAD:
  [eval/bench-name-bonus.md](eval/bench-name-bonus.md)).
- Lỗi resolve viết tắt (`[[CoQA dataset]]` coi như link hợp lệ theo chữ cái đầu) → sửa gốc (`AliasMap.names`); lộ 48
  link gãy thật → `fix-links` nâng cấp: 6 redirect về đúng trang, 42 gỡ thành chữ thường.
- GPTQ: capture arXiv lấy TOÀN VĂN, chống trùng theo nguồn; note chỉ-abstract thừa đã xoá; trang GPTQ / Optimal Brain
  Quantization (OBQ) / Post-Training Quantization viết lại từ toàn văn. MCP: capture + ingest cùng lượt.
- Trang `auto-concept` chỉ được radar trỏ qua deep-link (Gaussian Splatting mồ côi) → MOC tự sinh `Bản đồ — Khái
  niệm tự xây từ radar` (repair giữ cập nhật; cũng là danh sách chờ duyệt). Note radar không bị đòi summary/alias.

**Đợt 5 (2026-09-20) — "wiki chỉ link wiki" + chặn 3 lỗi Gemini 3.1 Pro lặp lại:**
- Quy ước mới (`_SCHEMA` §2.5): trang wiki KHÔNG `[[link]]` note thô. Thân trích nguồn bằng link URL GỐC,
  `sources:` = slug trơn. Dọn: 29 link thân (GPTQ/OBQ/PTQ/AutoGPT) + 398 trang `sources` → vault cá nhân còn
  **0** link tới `00_Inbox` (trước: 536 mục ở 396 trang). Tự động ở `write_page` + `sb wiki repair`
  (`wiki.raw_cites_to_urls`, idempotent); note radar được miễn (danh sách `## Nguồn` là provenance bản tin).
- `wiki_save` nhận URL trong `sources` → **tự capture** về `00_Inbox` (arXiv = toàn văn) rồi trả `next_step`
  bắt agent đọc nguồn và viết lại trang. Root cause của "Gemini lưu AWQ mà không lưu paper".
- `save_page` TỪ CHỐI tên trang là nguyên tiêu đề paper viết HOA (tên trang là khoá khớp link/alias/search).
- Auto-link `evolve_neighbors` chặt lại: cosine ≥**0,62** + **mutual k-NN** (trang kia phải có trang mới trong
  top-10 láng giềng của nó). Đo trên vault: link đúng 0,624–0,691 (hạng 2–5), link sai 0,559–0,598 (hạng 11–35)
  → luật mới giữ GPTQ/PTQ, chặn cả 3 trang nén ngữ cảnh. Trang HUB rộng cũng không bị hút mọi trang con.
- AWQ: capture toàn văn arXiv 2306.00978 (50 KB) → viết `AWQ (Activation-aware Weight Quantization)` từ NGUỒN
  (bảng PPL Llama/Llama-2, $s=2$ → PPL 23,54→11,92, calibration nhỏ hơn 10×, TinyChat 3,2–3,3×); trang Gemini
  đổi tên thành ghi chú quyết định `AWQ hay GPTQ — chọn mặc định cho model mới` (6 link redirect); gỡ 3 back-link
  sai do auto-evolve (nén NGỮ CẢNH ≠ lượng tử hoá TRỌNG SỐ), nối đúng GPTQ/PTQ/Nén-mô-hình.

**Đợt 6 (2026-09-20) — query "không sai, không thừa" (ngân sách ngữ cảnh):**
- Đo trước: mỗi câu hỏi trả 12 trang ĐẦY ĐỦ = **15.406 token payload** (đỉnh ~19k) — trong khi đo trên 40 câu
  golden thì **39/40 câu đáp án nằm ngay trang hạng 1**. Tức phần lớn token là trả thừa, không phải trả đúng.
- `query_context(full_body=True)` nay tiêu `body_budget` = 12.000 ký tự từ trang hạng cao xuống: trang đầu
  nguyên văn → trang vừa hết ngân sách cắt theo MỤC khớp query nhất (`_fit_body`, kèm dòng `✂️ Mục chưa hiện`)
  → trang còn lại chỉ THẺ (`outline` danh sách mục + `links` + `body_omitted`). `_enrich_page_bodies` tôn trọng
  ngân sách (trước đây `answer()` nạp lại full → ngân sách vô nghĩa). `body_budget=0` = hành vi cũ.
- Kết quả: **15.406 → 6.543 token/câu (−58%)**, đáp án vẫn nằm trong payload **40/40**; recall trang-gold không
  đổi (100% @3/@5/@8 — xếp hạng không bị đụng). `index_matches` cắt còn 20 tên (từng chiếm 18% payload, tín hiệu
  yếu). `wiki_query` (chỉ snippet) ≈1.596 token; default `k` của hàm Python sửa 100 → 8 cho khớp inputSchema.
- Cửa thoát: `wiki_read` KHÔNG giới hạn (đọc cả nguồn thô) và mọi thẻ đều kèm `outline`/`links` → agent biết
  trang có gì mà xin tiếp. Hai lỗi thiết kế bắt được khi làm: chọn mục bằng BM25 cho idf=0 khi trang chỉ có 2
  mục (điểm bằng nhau → chọn bừa) → đổi sang mật độ từ-khoá; greedy knapsack giữ mục lạc đề khi mục đúng không
  vừa ngân sách → nay CẮT BỚT mục đúng thay vì thay bằng mục sai. Cả hai có test hồi quy.
- RAGAS chạy lại trên payload ĐÃ cắt (2026-09-20, 20 câu): answer_rate 1.000 · faithfulness **0.982** ·
  answer_relevancy 0.817 (88% trần 0.929) · context_precision **0.856** (trước 0.813) · context_recall **1.000**
  (trước 0.933). Tức cắt ngữ cảnh làm context TỐT LÊN (ít đoạn lạc đề hơn) mà câu trả lời không kém đi.
  faithfulness 0.982 đến từ ĐÚNG 1 câu (Hermes Agent) do generator thêm vế "(hoặc AI Hermes)" nguồn không nói —
  lỗi diễn đạt, không phải do thiếu ngữ cảnh (context của câu đó đầy đủ, không có dấu `✂️`). Câu "giá cổ phiếu
  ngày mai" bị TỪ CHỐI đúng → faithfulness N/A theo thiết kế. RAGAS nay chỉ lấy trang CÓ THÂN làm context.

**Soát hồi quy đợt 6 (bắt 4 tác dụng phụ, tất cả đã sửa + có test):**
1. **`evolve_neighbors` chậm 50 GIÂY** trên radar-vault (1.361 trang): luật mutual k-NN chạy `embeddings.cosine`
   bằng vòng Python → `wiki_save` qua MCP sẽ timeout. Chuẩn hoá ma trận MỘT LẦN + matmul numpy → **1,41s**
   (`_cosine_rows`; fallback vòng Python nếu thiếu numpy).
2. **Guard tên-HOA khoá luôn đường SỬA**: trang cũ có tên viết HOA sẽ không `wiki_save` được nữa → nay chỉ chặn
   khi TẠO MỚI (`decision == "add"`), trang đã tồn tại vẫn update/chữa được.
3. **Ngân sách đẩy `answer()` sang nhánh RAW**: trọng tài chấm "thiếu" trên bản cắt → lội note thô với
   `body_limit=None` (paper toàn văn 50 KB × 5) → tốn HƠN lúc chưa cắt. Nay: nới ngân sách WIKI lên 36k rồi chấm
   lại (rẻ, đúng tầng), chỉ khi vẫn thiếu mới đào raw, và mỗi note thô bị chặn 8.000 ký tự.
4. **`wiki_query` (k=100) bị gắn thẻ `outline`/`links` cho 100 trang** → tiết kiệm chỗ này tiêu chỗ khác; nay thẻ
   chỉ gắn ở đường đọc-thân (`full_body=True`).
- Đã kiểm lại phần KHÔNG bị ảnh hưởng: radar pipeline ghi file trực tiếp (không qua `write_page`) · `multihop`
  không gọi `query_context` · web chỉ nhận câu trả lời (không đọc `body`) · không test nào phụ thuộc `CLAUDE.md`.
  `sb eval multihop` chạy lại: recall bằng nhau, bandit vẫn đọc đa dạng hơn (0,566 < 0,585).
- ⚠️ Lần chạy đầu sau đợt này, radar-vault phải **embed lại 1.361 trang (~7 phút)** vì văn bản embed đã đổi ở đợt
  4 (thêm tên + summary). Một lần duy nhất, nightly gánh.

**Đợt 7 (2026-09-23) — soát 3 paper Gemini 3.1 Pro nạp + đo ĐỘ PHỦ nguồn:**
- Kiểm chứng thủ công: nguồn thô CÓ THẬT là toàn văn (PagedAttention 67 KB `fulltext: true`, MiniMax 66,9 KB) và
  mọi số Gemini kể đều khớp nguyên văn nguồn (20,4–38,2% · 55% beam search · 28,4× compute · 14,2× prefill ·
  109B). 4 trang mới tuân đúng quy ước mới: `sources` slug trơn, 0 link tới `00_Inbox`, có summary/type.
- NHƯNG **phân rã sai**: PagedAttention (31 mục) gói trong 1 trang 4 KB, giữ **4/99 số liệu, 0/63 công thức**,
  mất sạch phần Evaluation. Đã viết lại: [[PagedAttention]] (cơ chế khối + công thức + bảng throughput
  1,7–2,7×/2,7–8×/22×, chia sẻ 6,1–9,8% và 37,6–55,2%, block size 16) + [[vLLM]] (hệ thống: FastAPI, 8,5K Python
  + 2K CUDA, block engine, FCFS + all-or-nothing, swap vs recompute ≤20%, bảng cấu hình 13B/66B/175B). MiniMax
  3 trang thì hợp lý (kiến trúc / huấn luyện Indexer / kernel KV-outer) và giữ đủ 5/5 số chốt + 23 công thức.
- **Sửa TOOL (gốc rễ)**: đường agent `wiki_save` trước đây KHÔNG kiểm gì. Nay có `wiki.source_coverage` (0 LLM)
  → `wiki_save` trả `source_coverage` + `next_step` khi mỏng. Thước đo đã tự soát lại 4 lần trước khi tin:
  (1) bỏ tỉ lệ số-toàn-văn làm ngưỡng (mẫu số là mọi ô bảng → trang nào cũng ~5%, cảnh báo thành nhiễu) → dùng
  **số trong Abstract**; (2) lọc năm trích dẫn/URL theo TOKEN, không theo dòng (abstract là 1 dòng dài, lọc dòng
  làm mất sạch số); (3) nhận cả `$$display$$`; (4) so công thức sau CHUẨN HOÁ (`\ ` vs `\quad` từng làm công thức
  đúng bị báo mất). Bỏ ý định viết bộ "dọn link tự động theo cosine": đo thật cho thấy nó xoá link ĐÚNG
  (MiniMax⟷KV-outer cùng paper 0,616; AWQ⟷OBQ 0,559) mà giữ link SAI (PagedAttention⟷Mem0 0,661).
- Link sai do auto-evolve chạy CODE CŨ trong Antigravity (chưa restart): gỡ tay 3 link (Mem0⟷PagedAttention,
  LLMLingua⟷AWQ, KV-Cache-Sharing⟷AWQ) — luật mới (0,62 + mutual) sẽ không tạo chúng nữa. `repair` tự gỡ alias
  `vLLM` mà Gemini gán cho PagedAttention (trùng tiêu đề trang khác + sai nghĩa: vLLM xây TRÊN PagedAttention).
- Ghi chú quyết định AWQ+GPTQ: thêm bảng Table 9 (INT2-g64: OPT-6.7B 16,65→15,71; 13B 16,74→13,25) và đánh dấu
  rõ phần cơ chế ghép là **suy luận** (nguồn không mô tả quy trình) — trước đó viết như thể nguồn nói.

## Còn lại (có lý do)

- **6 trang khái niệm tự sinh 0 nguồn** (AI Agent, Công nghệ Tạo sinh, Enterprise AI, Học tăng cường, Multimodal
  AI, Tấn công mạng sử dụng AI — do `sb radar concepts` viết từ tin radar + kiến thức model) và **6 trang write-back
  `draft`** (Blockchain, Cryptocurrency, DeFi, Memcached, Orca (ADE), Sakana Fugu — MediaCrawler đã gộp): cần NGƯỜI
  duyệt / nạp nguồn — không tự đổi status hay gắn nguồn sau.
- **2 câu golden chưa top-1** ("Mem0 …" hạng 3, "cryptocurrency wallet" hạng 2): không chỉnh thêm công thức để
  tránh khớp quá sát bộ 40 câu.
- **Nhắc tên chưa link** (vault 88 · radar 1153): cascade cố ý không nối (cổng ngữ nghĩa / chỉ nối lần nhắc đầu).
- **Radar cặp cosine 0.88–0.94 còn giữ riêng** (hạ tầng vs đánh giá bảo mật agent, tự động hoá lập trình vs công
  việc, hệ sinh thái coding agent vs công cụ bổ trợ, MCP bảo mật vs kỹ năng…): liên quan nhưng khác phạm vi.
