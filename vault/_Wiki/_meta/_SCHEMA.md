---
type: schema
updated: 2026-07-23
---

# _SCHEMA — Hợp đồng bảo trì LLM-Wiki

> Cấu hình cho LLM agent khi làm việc với **lớp wiki** (`vault/_Wiki/`).
> Triết lý: thay vì RAG tra-cứu-lại-mỗi-query, LLM **biên dịch kiến thức MỘT LẦN** vào một
> wiki markdown liên kết chéo, rồi **giữ nó luôn cập nhật**. Wiki là artifact tích lũy —
> cross-reference đã có sẵn, mâu thuẫn đã được gắn cờ, synthesis đã phản ánh mọi nguồn đã đọc.
> Tham khảo: Karpathy "LLM Wiki"; Vannevar Bush "Memex" (1945).
> **Giải thích từng cơ chế đến bản chất: [`docs/KIEN-TRUC-PHUONG-PHAP.md`](../../../docs/KIEN-TRUC-PHUONG-PHAP.md).**

## 1. Ba lớp

| Lớp | Vị trí | Ai sửa | Tính chất |
|---|---|---|---|
| **Raw sources** | `vault/00_Inbox/` (thả mọi nguồn vào 1 chỗ) | Chỉ con người (curate). LLM **chỉ đọc, KHÔNG sửa** | Bất biến — nguồn sự thật |
| **Wiki** | `vault/_Wiki/` | **LLM sở hữu hoàn toàn** — tạo/sửa/liên kết | Artifact tích lũy, biên dịch lại từ nguồn |
| **Meta/Schema** | `_Wiki/_meta/` (index/log/persona/error_book) + `CLAUDE.md` | Con người + LLM cùng tiến hoá | Cấu hình workflow |

Con người: tìm nguồn, hỏi câu đúng, định hướng. LLM: tóm tắt, liên kết chéo, sắp xếp, ghi sổ.

## 2. Loại trang trong `_Wiki/`

**Layout PHẲNG**: mọi trang nằm trực tiếp trong `_Wiki/*.md` (không subfolder). `_meta/` chứa
index/log/persona/schema/error_book; `archive/` (tạo khi cần) chứa trang đã archive.

> **Quy ước `type:` THỐNG NHẤT toàn hệ**: MỌI note (raw `00_Inbox`, template `_Templates`, trang
> `_Wiki`) đều khai field `type:` ở dòng đầu frontmatter + GIỮ `tags` (facet Obsidian nav; mcp đọc
> `type/learning`). Giá trị khác theo lớp: **wiki** dùng enum bảng dưới (concept/entity/note/guide/
> moc); **raw/template** dùng *capture-kind* (web-capture · rss-capture · meeting · decision ·
> file-capture · learning · report · daily · investigation · architecture…). `_build_note` tự trích
> `type:` từ tag `type/<kind>` đầu tiên → raw + template + wiki đồng nhất một FIELD.

| `type` | Mục đích | Vào orphan/dream? | Ví dụ |
|---|---|:--:|---|
| `concept` | Khái niệm tổng hợp từ ≥1 nguồn | ✅ | `GraphRAG.md` |
| `entity` | Người / dự án / tổ chức / sản phẩm | ✅ | `Neo4j.md` |
| `note` | Trang thông tin/tổng hợp (radar, save_learning) — nhẹ hơn concept | ✅ | `Agentic RAG.md` |
| `guide` | Hướng dẫn / tài liệu vận hành (nav) | ❌ (trong `_NAV_TYPES`) | `Hướng dẫn — …` |
| `moc` | Bản đồ nội dung (Map of Content) | ❌ (trong `_NAV_TYPES`) | `index.md`, `Bản đồ — …` |
| `persona` | Hồ sơ chủ nhân (`_meta/_Persona.md`) | — | `_Persona.md` |
| `schema` / `decision` | File này / trang quyết định | — | `_SCHEMA.md` |

> `_NAV_TYPES = {moc, guide}` → loại khỏi orphan/weak-tie/coverage (đúng: trang nav không phải
> tri thức từ nguồn). Trang `note` tích luỹ đủ chín có thể nâng thành `concept`.

> **TÊN TRANG = TÊN KHÁI NIỆM** ngôn ngữ tự nhiên, vì tên là khoá khớp link/alias/tìm kiếm:
> `AWQ (Activation-aware Weight Quantization)`, KHÔNG phải nguyên tiêu đề paper viết HOA
> (`AWQ: ACTIVATION-AWARE WEIGHT QUANTIZATION FOR ON-DEVICE…`) — `save_page` TỪ CHỐI kiểu này.
> Tiêu đề đầy đủ của paper để trong thân + `aliases`.

### Frontmatter chuẩn (entity/concept/note)
```yaml
---
type: concept            # concept | entity | note | guide | moc | persona | schema | decision
tags: [domain/...]       # namespace như CLAUDE.md
aliases: [Đồ thị tri thức, ナレッジグラフ, Knowledge Graph, KG]   # ĐỦ 3 NGỮ (VN/JP/EN) — §2.4
summary: "Một dòng tóm tắt trang."     # BẮT BUỘC entity/concept — nuôi auto-link T1 + index.md
sources: [2026-07-20_Knowledge_graph]   # SLUG TRƠN note thô — KHÔNG [[...]] (§2.5 wiki chỉ link wiki)
updated: 2026-07-20      # ngày sửa gần nhất
status: draft            # draft | review | evergreen | unverified | superseded
source_count: 3          # số nguồn đã tích hợp
review_by: 2026-12-01    # (tùy chọn) quá hạn → lint đề xuất archive (temporal hygiene)
superseded_by: ""        # (tùy chọn) trang thay thế nếu status=superseded
---
```
> `status` thực tế đang dùng: `draft` (mới/đang hoàn thiện), `review` (chờ duyệt), `evergreen`
> (đã chốt). `unverified`/`superseded` hợp lệ khi cần.

### 2.4. Aliases đa ngữ & `summary` (nền cho auto-wikilink)
- **`aliases` khai đủ VN / JP / EN** cho entity/concept → cách RẺ NHẤT đa-ngữ-hoá matching
  (T0 Aho-Corasick khớp alias, 0 model). `[[Đồ thị tri thức]]` hay `[[KG]]` đều resolve đúng.
- **`summary` bắt buộc** cho entity/concept: T1 linking dùng làm *profile embedding*, `index.md`
  dùng làm dòng catalog. `sb wiki lint` cảnh báo trang thiếu `aliases`/`summary`.

### 2.5. WIKI CHỈ LINK WIKI (2026-09-20)
`[[...]]` chỉ dành cho trang trong `_Wiki/`. Trang wiki KHÔNG `[[link]]` sang note thô
(`00_Inbox/`, `Daily/`, `_Templates/`):
- **Thân trang**: trích nguồn bằng link URL GỐC — `[GPTQ paper](https://arxiv.org/abs/2210.17323)`;
  nguồn không có URL (note viết tay, file .docx) → viết nhãn chữ thường, không link.
- **`sources:`**: slug trơn (`2026-09-19_arxiv_221017323_GPTQ…`). Obsidian coi wikilink trong
  properties là link thật → đồ thị wiki lẫn nút `00_Inbox` và nút "ma" cho nguồn đã mất.
- **Vì sao**: điều hướng đúng tầng (bấm khái niệm ra khái niệm; cần nguồn thì ra PAPER GỐC, không
  ra bản copy), đồ thị wiki sạch. Provenance KHÔNG mất: `sources` + `source_count` + `wiki_status`
  trên note thô vẫn truy được cả hai chiều.
- **Tự động**: `wiki.write_page` (mọi đường ghi) + `sb wiki repair` chuyển `[[note-thô|nhãn]]` →
  `[nhãn](url)` (`wiki.raw_cites_to_urls`), idempotent. **Miễn trừ**: note radar (tag `type/radar`)
  giữ danh sách `## Nguồn` dạng `[[tin]]` — pipeline `sb radar notes` sở hữu và viết lại mỗi đêm.

## 3. Quy ước liên kết

- Trỏ **trang wiki khác**: `[[GraphRAG]]` — tên trang ngôn ngữ tự nhiên, có dấu cách.
- Trích **nguồn raw**: link URL gốc `[Wikipedia: Knowledge graph](https://…)` — §2.5, KHÔNG `[[slug]]`.
- Trang wiki **KHÔNG trùng tên** note raw (raw slug `Knowledge_graph`; wiki `Knowledge Graph`).
- Ưu tiên link **2 chiều**; chỉ `[[link]]` tới trang ĐÃ CÓ hoặc entity tạo trong cùng lần ingest
  (luật Error Book `dangling_link`).

## 4. Workflow

### 4.1. INGEST (`sb wiki ingest`, tự động — LLM `task=compile`)
1. Đọc nguồn raw. Ledger hash + frontmatter `wiki_status: ingested` bỏ qua nguồn chưa đổi
   (idempotent). Sau khi nạp thành công: **đóng dấu meta** trên note
   (`wiki_status` / `ingested_at` / `ingested_hash`) — chỉ 3 field, **không đụng body** — để
   MCP `list_notes` / web IngestPanel / CLI đồng bộ (tránh lệch path abs/rel theo CWD).
2. **Phân rã 1 nguồn → 1 hoặc NHIỀU trang** liên kết chéo (concept chính + entity con). TÍCH HỢP,
   không chép. `--verify` (WiCER): probe→pin fact mất→recompile, chống mất fact.
   **Tuân theo quy tắc phân rã §4.1.1 dưới đây.**
3. Gắn cờ `> ⚠️ Mâu thuẫn:` nếu trái claim cũ (KHÔNG ghi đè im lặng).
4. Cập nhật `index.md`; append `log.md`: `## [YYYY-MM-DD] ingest | <nguồn>`.
5. Error Book nhét luật (lỗi lặp trước) vào compile prompt → LLM ngừng lặp lỗi.
6. **Ingest qua agent (MCP delegate — Claude Code / Antigravity / Cursor tự viết):** "thêm nguồn vào
   não" = `capture_from_url`/`capture_file` (ingest=true) → viết trang NGAY trong cùng lượt bằng
   `wiki_save(type=concept|entity, summary, sources=[note thô], aliases)`. Chỉ điều NGUỒN nói (kiến
   thức nền → ghi rõ hoặc bỏ), trích nguồn inline bằng link URL GỐC `[Nhãn](https://…)` (§2.5 — KHÔNG
   `[[slug]]`), giữ nguyên số/công thức/bảng; paper đủ
   vấn đề → phương pháp → thí nghiệm → hạn chế; `## Liên quan` chỉ trang thật sự liên quan. Nguồn
   paper arXiv: capture tự lấy TOÀN VĂN; `fulltext: false` = chỉ abstract → báo người dùng.

#### 4.1.1. QUY TẮC PHÂN RÃ NGUỒN (Decomposition Standard)

> Triết lý: **Concept-level granularity** — không quá mịn (statement), không quá thô (monolith).
> Cơ sở: Proposition Chunking (Chen 2024), HiRAG (ACL 2025), Multi-granularity Extraction
> (M2Edit/AAAI 2025), Zettelkasten atomicity, dữ liệu thực vault (HippoRAG→15 trang,
> WiCER→15, MRL→8, RAGAS→2).

**5 loại trang phân rã từ nguồn:**

| Loại | `type` | Khi nào | Kích thước |
|---|---|---|---|
| **A. Anchor** (framework/method chính) | `concept` | Luôn — 1 nguồn = 1 anchor | 500–2000 từ |
| **B. Sub-concept** (kỹ thuật con tái sử dụng) | `concept` | Concept X đáng-tra-lại từ nguồn khác | 300–1000 từ |
| **C. Entity** (dataset/tool/org) | `entity` | Tên riêng + URL/repo | 200–800 từ |
| **D. Update** | — | Concept **đã có** trong wiki | +1–3 đoạn |
| **E. NOOP** | — | Quá cụ thể, chỉ có ý nghĩa trong nguồn gốc | 0 |

**7 tiêu chí quyết định TÁCH hay GIỮ** (scoring ≥4 "tách" → tách riêng):

1. **Reusability**: nguồn khác có thể nhắc X? (QUAN TRỌNG NHẤT)
2. **Đã tồn tại**: X có trang rồi → UPDATE, không tạo mới
3. **Named**: X có tên riêng (method/dataset/tool)?
4. **Kích thước**: đủ ≥300 từ cho 1 trang?
5. **Source count**: bao nhiêu nguồn nói về X? (1 nguồn → giữ; ≥2 → tách)
6. **Scope**: tổng quát hay cụ thể cho nguồn?
7. **Graph hub**: X sẽ là hub (nhiều link) hay leaf?

**Sizing guide** (dựa trên thực tế vault):

| Nguồn | Raw size | Wiki pages |
|---|---|---|
| Ngắn (≤6 trang, <50KB) | <50KB | 2–4 trang |
| Trung (7–15 trang, 50–100KB) | 50–100KB | 5–10 trang |
| Dài (>15 trang, >100KB) | >100KB | 8–20 trang |

**Grow on demand**: bắt đầu gộp (ít trang), tách dần khi có nguồn thứ 2 nói về X.
Mỗi trang 300–2000 từ; <300 → merge vào trang khác; >2000 → cân nhắc tách sub-concept.

**Anti-patterns CẤM:**
- ❌ 1 paper = 1 trang monolith
- ❌ Tách theo section (Related Work ≠ concept)
- ❌ Mỗi claim/statement = 1 trang (orphan hell)
- ❌ Copy nguyên text (vi phạm TÍCH HỢP)
- ❌ Tạo trang trùng trang đã có

### 4.2. QUERY (`sb wiki query`/`ask`, `--multihop` cho câu đa-hop)
1. Đọc `index.md` trước → hybrid search (BM25+cosine+title+recency+PPR) → trang liên quan.
2. Tổng hợp câu trả lời **kèm trích nguồn** `[[...]]` theo mẫu báo cáo phù hợp.
3. Câu trả lời có giá trị → **lưu thành trang wiki** (`wiki_save`, đừng để trôi vào chat).
4. Câu đa-hop: compositional retrieval (traverse `[[link]]` + bandit + sufficiency).

### 4.3. LINT (`sb wiki lint` + `sb wiki errorbook`, định kỳ, 0 LLM)
Rà + đề xuất: mâu thuẫn · orphan · broken link · stale · thiếu cross-ref · thiếu aliases/summary
· `review_by` quá hạn · write-back chưa review. Error Book giữ sổ 7 loại lỗi bền + biến lỗi lặp
thành luật. `--fix` = Layer-1 an toàn (rebuild index).

## 5. Các file trong `_meta/` (hệ thống — phần lớn KHÔNG sửa tay)

`_meta/` chứa file **hệ thống** (không phải trang tri thức) — đã lọc khỏi graph view. Ba loại:
tài liệu (người + LLM đọc/sửa), **trạng thái do máy tự ghi** (đừng sửa tay), và **cache** (tái
tạo được, gitignore).

| File | Là gì | Ai ghi | Git | Sửa tay? |
|---|---|---|:--:|---|
| `index.md` | Catalog mọi trang: `- [[Trang]] — tóm tắt`. **Đọc đầu tiên khi query.** | LLM (`sb wiki index`, mỗi ingest) | ✅ theo dõi | Không — **sinh lại được** |
| `log.md` | Nhật ký *append-only*: `## [YYYY-MM-DD] <op> \| <title>` | mọi lệnh (ingest/query/lint/save) | ✅ theo dõi | Không |
| `_Persona.md` | Hồ sơ chủ nhân → tiêm vào mọi câu trả lời | `sb wiki persona` (LLM) | ✅ theo dõi | Được (rồi để `status: evergreen`) |
| `_SCHEMA.md` | **File này** — hợp đồng bảo trì wiki | người + LLM co-evolve | ✅ theo dõi | Được |
| `.radar_seen.json` | **Ledger chống-lặp crawl**: list URL ĐÃ nạp, giữ **5000 GẦN NHẤT** (theo thứ tự chèn, KHÔNG alphabet — kẻo prune oan link mới) → mỗi tin nạp đúng 1 lần | `radar crawl` (máy) | ✅ theo dõi | **KHÔNG** — xoá = re-crawl thành note trùng |
| `.error_book.jsonl` | Sổ lỗi bền 7 loại (evolvability, constraint injection) | `sb wiki errorbook` (máy) | ❌ gitignore | Không |
| `.embcache.json` | Cache vector embedding (tăng tốc search/link) | search/link (máy) | ❌ gitignore | Không |
| `.linkcache.json` | Cache auto-link (chỉ vault cá nhân) | linking (máy) | ❌ gitignore | Không |

> **Về `.radar_seen.json` — KHÔNG phải lỗi, chỉ là file trạng thái máy ghi:** nó JSON hợp lệ, bị
> **chặn trần 5000 dòng** (không phình vô hạn). Vì được **theo dõi trong git và ghi lại mỗi lần
> crawl**, nó **đổi liên tục** và có thể **xung đột khi merge/pull** (nightly ghi ↔ `backup.ps1`
> pull). Cách xử lý: lấy bản mới hơn (`git checkout --theirs`) hoặc union — ledger chỉ cần chứa các
> URL đã thấy, thừa vài dòng **vô hại**. Muốn hết xung đột hẳn: **gitignore** nó (đánh đổi: máy mới
> clone sẽ crawl lại 1 lượt, nhưng khớp-chủ-đề sẽ gộp về note cũ nên không sinh trùng lâu dài).

## 6. Bối cảnh lịch sử (GraphRAG/Neo4j — ĐÃ GỠ)

Dự án từng có tầng GraphRAG/Neo4j/embedding-RAG (Phase 0–20), **đã gỡ ở pivot 2026-06-20**. Ở
quy mô vừa (~vài trăm trang), `index.md` + wiki liên kết + hybrid search là **đủ** — 0 Neo4j,
0 vector DB. Xem `git log` nếu cần bối cảnh cũ; **đừng** khôi phục các lệnh `sb ask`/`build_graph`.

## 7. Cơ chế đang chạy (chi tiết ở docs/KIEN-TRUC-PHUONG-PHAP.md)

WiCER (chống mất fact) · Error Book (tự-tiến-hoá, constraint injection) · hybrid search (BM25 +
cosine + title-boost + recency + PPR liên tưởng) · reranker cross-encoder opt-in (`SB_RERANKER`
hoặc toggle web 🎯 "Chính xác cao") · cascade auto-wikilink (T0 Aho-Corasick / T1 margin / semantic
gate) · multi-hop bandit (CLI `--multihop` / MCP `wiki_read` / toggle web 🔎 "Đa bước") ·
memory evolution (add/update/supersede) · multi-AI routing (compile/cheap/privacy).
