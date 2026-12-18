# Luồng chi tiết — Từng pipeline một (đồng bộ với code)

> Giải thích TỪNG luồng dữ liệu, kèm sơ đồ mermaid + tên hàm THẬT trong code để tra thẳng.
> Cập nhật cùng code. Tổng quan: [huong-dan-tong-quan.md](huong-dan-tong-quan.md) · điểm yếu: [diem-yeu-va-gioi-han.md](diem-yeu-va-gioi-han.md).

Kiến trúc 3 lớp: **raw** (`00_Inbox/`, bất biến) → **wiki** (`_Wiki/`, LLM sở hữu) → **_meta** (index/log/persona/error_book). Mọi LLM qua `llm.complete(task=…)`; embedding qua `embeddings.embed`; đọc note qua `vault_io`.

---

## 1. Luồng CAPTURE — thả nguồn vào kho

```mermaid
flowchart LR
    U[Người dùng] -->|url/file/text| CAP[capture.py]
    CAP -->|fetch + convert markdown| RAW[("00_Inbox/*.md<br/>raw, immutable")]
```

- **Vào:** URL / file `.docx/.pdf/.pptx` (qua `office.py`) / văn bản dán (MCP `capture_text`).
- **Hàm:** `capture.capture_from_url/file/text` → ghi note markdown + frontmatter `source:` vào `00_Inbox/`.
- **Ra:** note raw BẤT BIẾN. LLM chỉ ĐỌC, không sửa (guardrail §6).
- CLI: `sb capture url|file|upgrade`.

---

## 2. Luồng INGEST — biên dịch raw → wiki (LLM + Error Book)

```mermaid
flowchart TD
    RAW[("00_Inbox raw")] --> ING[wiki.ingest]
    ING -->|hash ledger: bỏ nguồn chưa đổi| SKIP{đã đổi?}
    SKIP -->|không| STOP[skip]
    SKIP -->|có| EB[errorbook.open_constraints]
    EB -->|luật lỗi lặp| CP[_compile_prompt<br/>+ constraint injection]
    CP --> SYN[_synthesize → LLM task=compile]
    SYN --> PAGES[_parse_pages: 1 nguồn → N trang]
    PAGES --> WR[_write_pages_evolving<br/>ADD/UPDATE/NOOP + link 2 chiều]
    WR --> IDX[rebuild_index] & LOG[log_event]
```

- **Cốt lõi LLM-Wiki:** 1 nguồn → NHIỀU trang liên kết chéo (Karpathy: "a source touches 10-15 pages").
- **Bước:**
  1. `_src_hash` + `.ingest_ledger.json`: nguồn KHÔNG đổi → `skip` (tiết kiệm token).
  2. `errorbook.open_constraints(vault)` → luật NL từ lỗi lặp trước → **nhét vào** `_compile_prompt` (evolvability, xem §4).
  3. `_synthesize` → `llm.complete(task="compile")` → `_parse_pages` tách `=== PAGE: … ===`.
  4. `--verify` (opt-in): `_synthesize_verified` WiCER — probe→chấm→pin fact mất→tổng hợp lại (≤2 vòng, chống mất fact).
  5. `_write_pages_evolving` → mỗi trang qua **memory evolution** (§5).
- CLI: `sb wiki ingest <note> [--verify]`. **Cần LLM.**

---

## 3. Luồng SEARCH — truy hồi lai (hybrid, 0 LLM)

```mermaid
flowchart LR
    Q[câu hỏi] --> TOK[tokenize + lọc stopword Việt/Anh]
    TOK --> BM25[BM25 lexical] & COS[cosine embedding]
    BM25 & COS --> MIX[gộp điểm]
    MIX --> TB[+ thưởng KHỚP-TIÊU-ĐỀ] --> RC[+ recency prior nhẹ]
    RC --> FIL[lọc archived/superseded/sensitive] --> HITS[top-k trang]
```

- **Hàm:** `wiki.search(vault, q, k)` → hit có `.title`. Nền cho mọi truy hồi.
- **Tín hiệu:** BM25 (khớp từ) + cosine (khớp nghĩa, đa ngữ) + **title-boost** (tìm đúng "trang tên nó") + **recency** (mới hơn nhỉnh, không lấn relevance).
- **Lọc:** `_is_active` (bỏ `archive/`, status archived/superseded) + `is_sensitive_note`.
- Dùng bởi `sb wiki query`/`ask` và MCP `wiki_query`.

---

## 4. Luồng ANSWER — truy hồi + báo cáo theo mẫu (1-shot)

```mermaid
flowchart LR
    Q[câu hỏi] --> QC[query_context: index-first + search + 1-hop neighbor]
    QC --> DM[detect_mode: qa/news/deepdive/daily/compare/decision]
    DM --> TMPL[chọn _REPORT_TEMPLATES]
    TMPL --> PMT[+ persona + full-body trang]
    PMT --> LLM[llm.complete task=compile]
    LLM --> ANS[câu trả lời trích [[nguồn]] từng ý]
```

- **Hàm:** `wiki.answer(vault, q, k, mode)`. `query_context` đọc `index.md` TRƯỚC rồi hybrid search + mở 1-hop wikilink.
- **Mẫu báo cáo:** `detect_mode` đoán loại → template phù hợp (kết luận trước → chi tiết trích nguồn → độ tin). `daily/news` nhồi thêm `_recent_activity_block` (log.md + trang mới).
- **Persona:** `load_persona` tiêm hồ sơ chủ nhân → "AI của bạn".
- CLI: `sb wiki ask "<hỏi>" [--mode …]`. **Cần LLM** (thiếu → trả pages).

---

## 5. Luồng MULTI-HOP — compositional retrieval + bandit (SOTA)

```mermaid
flowchart TD
    Q[câu hỏi] --> ST{open-ended?}
    ST -->|có| BF[browse-first: đọc index trước]
    ST -->|không| SF[search-first]
    BF & SF --> SEED[seed frontier = search top-k]
    SEED --> PICK[_bandit_pick: relevance − W·trùng + C·UCB<br/>seed giữ title-boost]
    PICK --> READ[đọc full trang → evidence]
    READ --> LINK[thêm [[link]] RA vào frontier]
    LINK --> SUF{_judge_answerable đủ chưa?}
    SUF -->|đủ| SYN[tổng hợp theo mẫu]
    SUF -->|chưa| BUD{budget Tmax / patience?}
    BUD -->|còn| PICK
    BUD -->|hết| SYN
```

- **Hàm:** `wiki.answer_multihop` → `_traverse` (0 LLM, tách riêng để A/B) + tổng hợp.
- **Bandit budget (arXiv 2510.18633):** `_bandit_pick` chọn trang frontier reward cao nhất = `relevance − 0.25·max_sim_đã_đọc + 0.1·UCB`. **Seed từ search giữ title-boost** (kiểm chứng eval: nếu để cosine-thuần → đọc trang gần-nghĩa trước trang-đúng-tên, rank tệ hơn). Thiếu embedding → FIFO (không sập).
- **Dừng:** đủ (`_judge_answerable`≥4) / hết `max_steps=15` (Tmax) / `patience=3` bước không thêm link.
- **A/B đo được:** bandit ≥ FIFO (recall bằng, rank bằng, **trùng thấp hơn**) — xem [eval/multihop-report.md](eval/multihop-report.md).
- CLI: `sb wiki ask "<hỏi>" --multihop`. MCP: tool `wiki_read` cho agent tự traverse. **Web:** toggle 🔎 "Đa bước" ở tab Trò chuyện (server-side, kèm `history`).

---

## 6. Luồng ERROR BOOK — tự sửa lỗi bền (evolvability, SOTA)

```mermaid
flowchart LR
    LINT[lint detectors 0-LLM] --> DISC[discover: upsert sổ .error_book.jsonl]
    DISC --> CON[open_constraints: luật NL/loại lỗi]
    CON -.->|inject| INGEST[compile prompt §2]
    DISC --> FIX1[Layer-1 autofix: rebuild index]
    DISC --> FIX2[Layer-2 verify_facts_llm: đối chiếu nguồn]
    FIX1 & FIX2 --> VC[verify_close: lỗi hết → đóng]
```

- **Khác lint (phát hiện 1-lần):** Error Book GIỮ sổ + **biến lỗi lặp thành LUẬT** nhét vào ingest lần sau → LLM ngừng lặp.
- **Vòng đời:** discover → attribute → constrain → **inject** → verify → close.
- **7 loại:** dangling_link · incomplete_page · malformed_ref · unseen_overwrite · index_inconsistency · unsupported_fact · cross_page_contradiction.
- **2 lớp sửa:** Layer-1 `autofix` (0 LLM, rebuild index) · Layer-2 `verify_facts_llm` (LLM opt-in).
- **Hàm:** `errorbook.discover/open_constraints/autofix/verify_facts_llm/verify_close`.
- CLI: `sb wiki errorbook [--fix] [--verify-facts N]`. Chạy mỗi đêm (§8).

---

## 7. Luồng MEMORY EVOLUTION — ghi wiki thông minh (A-MEM/Mem0)

```mermaid
flowchart TD
    SAVE[wiki_save / _write_pages_evolving] --> RA[resolve_action]
    RA --> D{quyết định}
    D -->|khái niệm mới| ADD[tạo trang + auto-link 2 chiều]
    D -->|đã có trang| UPD[merge_page: BỔ SUNG, không đè]
    D -->|claim cũ SAI| SUP[supersede_claim → ## Đã thay thế]
    D -->|trùng khít| NOOP[bỏ qua]
    UPD & SUP --> EV[evolve_neighbors: rà trang trỏ tới → cập nhật lan toả]
```

- **Không tạo trùng:** `resolve_action` quyết ADD/UPDATE/NOOP TRƯỚC khi ghi.
- **Cập nhật = tích hợp:** `merge_page` bổ sung, gắn cờ `⚠️ Mâu thuẫn` nếu trái claim cũ; `supersede_claim` đưa claim sai vào `## Đã thay thế (lịch sử)`.
- **Lan toả:** `evolve_neighbors` rà các trang trỏ tới trang vừa đổi.
- MCP: `wiki_save`/`wiki_update`/`wiki_supersede` trả `decision` + `review_neighbors`.

---

## 8. Luồng RADAR — tin công nghệ 2 lớp (vault riêng)

```mermaid
flowchart LR
    RSS[RSS feeds] --> CR[radar crawl: lọc AI/IT + dedup + lọc ngày]
    CR --> INB[("radar-vault/00_Inbox")]
    INB --> EN[radar enrich: fetch trang gốc nếu ngắn]
    EN --> NOTES[radar notes: Gemini gom theo lô]
    NOTES --> TWO[2 lớp/chủ đề: TÓM TẮT ↔ CHI TIẾT]
    TWO --> STABLE[khớp chủ đề ỔN ĐỊNH → gộp vào note cũ, zero-loss]
    STABLE --> WL[autolink TỪ KHOÁ → wikilink giữa trang, kiểu Wikipedia]
```

- **Vault riêng** `radar-vault/` (vòng đời khác vault cá nhân).
- **Hàm:** `radar.crawl` (0 LLM, `_is_relevant` lọc AI/IT) → `radar.enrich` → `radar.synthesize_notes` (Gemini `task=cheap`, gom ≤60 tin/lô) → 2 lớp note; chủ đề tái xuất khớp cosine → tích hợp union zero-loss (không mất fact).
- **Wikilink từ khoá (0 LLM):** LLM trả `TỪ KHOÁ` mỗi chủ đề → frontmatter `aliases` note tóm tắt (merge giữ cũ vì note bị rewrite); trang cũ chưa có → `backfill_aliases` suy từ tiêu đề (tên riêng Latin `_brandish` + cụm tách dấu câu, df-filter 2 mức: tên riêng 25% / cụm Việt thuần ~8% chống từ-vựng-chung) → `wikilink.run(apply=True, review=False, gate=_LINK_GATE)` nối mention → trang chủ đề ("NVIDIA" → trang NVIDIA). **`gate` = cổng ngữ nghĩa BẮT BUỘC:** alias radar là cụm đa nghĩa ("tiện ích", "giao thông"…) nên MỌI link phải đạt cosine (ngữ cảnh quanh mention ↔ tiêu đề trang đích); không đạt hoặc offline/mất model → KHÔNG link (precision-first, không đoán mò). Gray bỏ, không spam review.
- CLI: `sb radar crawl|enrich|notes|terms|dedupe|autolink`.

---

## 9. Luồng NIGHTLY — bảo trì tự động ($0, GitHub Action)

```mermaid
flowchart LR
    CRON[cron 23:00 UTC] --> R[radar: crawl + notes + index]
    CRON --> V[vault: dream + lint + errorbook --fix + index]
    R & V --> COMMIT[commit + push cả 2 vault]
```

- **File:** `.github/workflows/nightly.yml`. Radar dùng Gemini; vault bảo trì **0 LLM**.
- Ghi báo cáo CUỐN `docs/nightly-latest.md` (overwrite, không phình). Error Book `--fix` chạy mỗi đêm (evolvability tự động).

---

## 10. Luồng MCP — mặt phẳng đa-client (Claude/Antigravity/Cursor)

```mermaid
flowchart LR
    AGENT[AI agent] -->|JSON-RPC stdio| SRV[mcp_server._dispatch]
    SRV --> T1[read_brain/wiki_query: tra + nhồi report_template]
    SRV --> T2[wiki_read: full trang + [[link]] → multi-hop]
    SRV --> T3[wiki_save/update/supersede: memory evolution]
    T1 & T2 & T3 --> VAULT[(vault)]
```

- **1 vault, nhiều client.** Tool TỰ NHẬN DIỆN vault (tech-radar vs secondbrain).
- `read_brain`/`wiki_query` tự nhồi `report_template` khi câu hỏi dạng báo cáo → client nào cũng "chịu dùng mẫu".
- `wiki_read` cho agent **tự** compositional traverse (agent-native, §5).
- Đã fix JSON-RPC bền: binary readline + echo protocolVersion + response chuẩn (đúng 1 result|error).

---

## 11. Luồng EVAL — đo lường (deterministic, 0 LLM lõi)

```mermaid
flowchart TD
    GOLD[golden_qa.jsonl] --> SNAP[vault_snapshot: bản sao vault]
    SNAP --> QA[eval qa: query_context → recall@1/3/5/8]
    SNAP --> RG[eval ragas: answer → faithfulness · relevancy+trần · context P/R]
    GOLD --> MH[eval multihop: bandit vs FIFO → recall@budget + trùng]
    QA & RG & MH --> REP[docs/eval/*.md]
```

- **Recall:** `retrieval_report` — đo đúng đường production `query_context` (không phải `search()` trần).
- **RAGAS:** `ragas_eval.evaluate` — judge `llm.complete(task=cheap)`, lỗi parse = None (không tính 0).
- **Bandit A/B:** `compare_multihop` — recall@budget + hạng gold + độ trùng (bandit ≥ FIFO).
- CLI: `sb eval qa` · `sb eval ragas` · `sb eval multihop` · `sb eval golden` (sinh nháp).

---

> **Đọc theo thứ tự người dùng thường đi:** capture (1) → ingest (2) → hỏi qua answer (4) hoặc multi-hop (5) → nightly (9) tự bảo trì (errorbook 6, radar 8). Đo lường (11) chứng minh; MCP (10) là mặt tiền cho AI.
