# Giải thích TOÀN BỘ dự án — Second Brain (LLM-Wiki), từng phần một

> **Mục đích tài liệu:** giải thích **mọi phần** của dự án — từ triết lý nền, engine Python, mặt
> tiền web, MCP, cài đặt, kiểm chứng, đến kiểm thử — **kèm nguồn ý tưởng rõ ràng** cho từng kỹ thuật.
> Diễn giải tiếng Việt; thuật ngữ + định danh code giữ tiếng Anh.
>
> **Cách đọc:** đây là bản đồ tổng. Muốn đào sâu **thuật toán + "hơn SOTA ở đâu"** →
> [`docs/KIEN-TRUC-PHUONG-PHAP.md`](KIEN-TRUC-PHUONG-PHAP.md). Muốn **sơ đồ luồng + tên hàm** →
> [`docs/luong-chi-tiet.md`](luong-chi-tiet.md). Muốn **nhập môn từ số 0** →
> [`docs/huong-dan-tong-quan.md`](huong-dan-tong-quan.md). Hợp đồng bảo trì wiki →
> [`vault/_Wiki/_meta/_SCHEMA.md`](../vault/_Wiki/_meta/_SCHEMA.md).
>
> **Ghi chú về nguồn (cập nhật 2026-07-24):** MỌI nguồn là **công trình có thật** — kể cả các **mã arXiv
> `26xx`/`25xx`** mà bản nháp trước tôi lầm là "future-dated/không truy được": chúng **CÓ THẬT** trên arXiv
> (trong dòng thời gian của môi trường này), đã được **tải PDF về `00_Inbox` và ingest vào vault**. Vd WiCER
> `2605.07068` (Juan M. Huerta), "Retrieval as Reasoning" `2605.25480`, "Query Decomposition" `2510.18633`.
> **Con số đo** lấy từ `docs/eval/*`. Xem [Phần 12 — Bảng nguồn](#phần-12--bảng-nguồn-tham-khảo-tổng-hợp).

---

## Phần 0 — Trạng thái dự án (đã rà toàn bộ 2026-07-23)

Kết quả rà soát toàn diện tại thời điểm viết:

| Hạng mục | Kết quả |
|---|---|
| **Unit/integration test** (`uv run pytest`) | **302 passed** (~13s) |
| **Lint code** (`uv run ruff check .`) | All checks passed |
| **Typecheck web** (`npx tsc --noEmit`) | exit 0 |
| **Sức khoẻ wiki — vault cá nhân** (`sb wiki lint`) | **broken link = 0**; orphan 9, thiếu-alias 23 *(cảnh báo tư vấn)* |
| **Sức khoẻ wiki — radar-vault** | **broken link = 0**; orphan 13 |
| **Git** | `master` đồng bộ `origin/master`, cây sạch |
| **Quy mô** | 18 module engine · 15 API route web · 15 MCP tool · 19 file test |

**Kết luận hoàn thành:** vòng lõi **capture → ingest → wiki → truy hồi/trả lời → bảo trì** đã
xong, có kiểm chứng bằng số; mặt tiền **web Control Panel** + **wizard cài đặt 1 lệnh** + **nightly
tự động** đã xong; **MCP đa-client** chạy. Đây là hệ **dùng được thật, không phải prototype**. Việc
còn mở đều là *tuỳ chọn nâng cao* (xem [Phần 13](#phần-13--việc-còn-mở-đã-cân-nhắc-không-chặn-hoàn-thành)),
không phải nợ chặn.

---

## Phần 1 — Dự án là gì & nguồn gốc ý tưởng

### 1.1. Một câu
"Bộ não thứ hai": thay vì **RAG tra-cứu-lại** kho tài liệu trên mỗi câu hỏi, một LLM **biên dịch
kiến thức MỘT LẦN** vào **wiki markdown liên kết chéo** (`vault/_Wiki/`) rồi **giữ luôn cập nhật**.
Người dùng lo *tìm nguồn + hỏi câu đúng*; LLM lo *tóm tắt, liên kết chéo, ghi sổ*.

### 1.2. Nguồn gốc — đứng trên vai ai
| Ý tưởng nền | Nguồn | Dùng ở đâu trong dự án |
|---|---|---|
| **LLM-Wiki** — LLM biên dịch tri thức một lần vào wiki, không RAG lại | **Andrej Karpathy**, gist *"LLM Wiki"* ([link](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)) | Toàn bộ paradigm; ingest phân rã 1 nguồn → nhiều trang |
| **Memex** — bộ nhớ ngoài, liên kết theo liên tưởng | **Vannevar Bush**, *"As We May Think"*, The Atlantic, **1945** | Triết lý "external associative memory" |
| **Zettelkasten** — ghi chú nguyên tử + liên kết | **Niklas Luhmann** | `_Atomic/` + phân rã đa-trang + `[[link]]`; nền cho A-MEM |
| **PARA / Building a Second Brain** — tổ chức theo dự án/lĩnh vực | **Tiago Forte** | Cấu trúc thư mục `10_Projects/…` (tuỳ chọn) |

> Lịch sử: dự án **từng** có tầng GraphRAG/Neo4j/embedding-RAG (Phase 0–20), **đã gỡ ở pivot
> 2026-06-20** để về markdown-first nhẹ. `git log` giữ bối cảnh cũ.

### 1.3. Vì sao "biên dịch một lần" hơn RAG (bản chất)
RAG cổ điển **không bao giờ tổ chức lại** kiến thức: mỗi câu hỏi = cắt chunk thô → embed → lấy top-k
→ nhồi LLM. Chi phí "hiểu + tổ chức" trả **vô hạn lần**. LLM-Wiki trả chi phí đó **một lần lúc
ingest**; query-time gần như **0 LLM** (chỉ tìm trên tri thức đã chưng cất). Hệ quả đo được:
- **Chống nhiễu bản-trùng:** nhồi bản gần-trùng → naive RAG tụt **−20pp** recall@1, wiki **phẳng**
  (đã hợp nhất lúc ingest). `docs/eval/report.md`, `docs/noise-verification.md`.
- **Truy nguyên:** mọi ý trong wiki `[[slug|nhãn]]` về note raw → kiểm chứng được.
- **A/B trên vault thật:** compiled-wiki **95.7%** recall@8 vs naive-RAG **34.8%** — gap là
  *paradigm* (naive + hybrid + reranker vẫn ≤34.8%).

---

## Phần 2 — Kiến trúc tổng thể

### 2.1. Ba lớp bất biến hoá trách nhiệm
| Lớp | Vị trí | Ai sửa | Tính chất |
|---|---|---|---|
| **Raw sources** | `00_Inbox/` (+ `Daily/` `Notes/` từ web) | người curate; **LLM chỉ đọc** | bất biến — bằng chứng gốc |
| **Wiki** | `_Wiki/` (trang + `index.md` + `log.md`) | **LLM sở hữu hoàn toàn** | tích luỹ, liên kết chéo |
| **Schema/meta** | `_Wiki/_meta/` + `CLAUDE.md` | người + LLM co-evolve | index, log, error book, persona |

### 2.2. Hai vault, một engine
- `vault/` → MCP server **`secondbrain`** = kiến thức cá nhân.
- `radar-vault/` → MCP server **`tech-radar`** = tin công nghệ/AI.
- Phân biệt bằng `SB_VAULT_PATH`. Cùng một engine phục vụ cả hai.

### 2.2b. File hệ thống trong `_meta/` (KHÔNG phải trang tri thức)
`_Wiki/_meta/` chứa file hệ thống (lọc khỏi graph). Bảng đầy đủ + "sửa tay được không" ở
[`_SCHEMA.md` §5](../vault/_Wiki/_meta/_SCHEMA.md). Tóm tắt: `index.md`/`log.md`/`_Persona.md`/
`_SCHEMA.md` (theo dõi git) · **`.radar_seen.json`** = ledger chống-lặp crawl (list URL đã nạp, trần
**5000 gần nhất** theo thứ tự chèn — máy tự ghi, **đừng sửa tay**; theo dõi git nên đổi mỗi crawl →
đôi khi xung đột merge, xử lý bằng lấy bản mới/union, **vô hại**) · `.error_book.jsonl`/`.embcache.json`/
`.linkcache.json` = sổ lỗi + cache (gitignore, tái tạo được).

### 2.3. Bốn mặt tiền (cùng đọc/ghi 1 vault)
1. **CLI** `uv run sb …` (power-user).
2. **Web Control Panel** (Next.js, `localhost:8765`) — mặt tiền chính cho non-tech.
3. **MCP** (Claude Code / Claude Desktop / Cursor / Antigravity) — hỏi bằng ngôn ngữ tự nhiên.
4. **Obsidian** — đọc sâu + graph view trực tiếp trên file `.md`.

### 2.4. Stack
Python 3.11 + uv · Typer/Rich CLI · python-frontmatter · litellm (ingest) · onnxruntime/fastembed
(search/link) · pytest/ruff. Web: Next.js 15 (App Router) + React 19 + `marked`. **0 Neo4j, 0
vector DB** — `index.md` + hybrid search đủ ở quy mô vừa.

---

## Phần 3 — Engine Python (`tools/secondbrain/`) — từng module

> Import là `secondbrain`. Mỗi mục dưới: **vai trò · cách làm · nguồn ý tưởng**.

### 3.1. Nền tảng: `config.py` · `vault_io.py` · `llm.py` · `embeddings.py`

**`config.py`** — `Settings` đọc `.env` (biến `SB_*`); `model_for(task)` route model theo việc.
Biến chính: `SB_VAULT_PATH`, `SB_LLM_MODEL/COMPILE/CHEAP/PRIVACY/FALLBACK`, `SB_EMBEDDING_MODEL`,
`SB_RERANKER`.

**`vault_io.py`** — đọc/ghi note qua `python-frontmatter` (YAML + body). Mọi thao tác file đi qua
đây → nhất quán, dễ test.

**`llm.py`** — `complete(prompt, task=...)`: mọi lời gọi LLM đi qua một cửa. Route đa-model + chuỗi
`SB_LLM_FALLBACK` + `num_retries=3` backoff (429/503 không rớt).
> **Nguồn:** *multi-model routing / fallback chain* là pattern vận hành LLM sản xuất (litellm). Ý
> "đúng model cho đúng việc" = cost-first + privacy-first (xem [3.14](#314-multi-ai-routing-llmpy--configpy)).

**`embeddings.py`** — `embed()` + `embed_cached()` (cache vector theo **hash nội dung + tên model**)
+ `rerank()` (cross-encoder). Model **mặc định EmbeddingGemma-300M int8** chạy **thẳng onnxruntime**
(không qua fastembed vì cần output `sentence_embedding` đã bake mean-pool→Dense Matryoshka→normalize,
fastembed lấy nhầm `last_hidden_state`). Cache model **GHIM** vào repo `.fastembed_cache/` (KHÔNG để
rơi `%TEMP%` — Windows dọn temp xoá `model.onnx` → tầng ngữ nghĩa **degrade âm thầm**).
> **Nguồn model:** EmbeddingGemma-300M (**Google**, `onnx-community/embeddinggemma-300m-ONNX`);
> tuỳ chọn mpnet đa ngữ (**Microsoft/sentence-transformers**), Qwen3-Embedding-0.6B (**Alibaba**).
> **A/B:** `docs/eval/bench-embeddinggemma.md` (Gemma thắng mpnet+Qwen3 EN+JA), `bench-qwen3.md`.

### 3.2. `capture.py` — nạp nguồn thô (0 LLM)
`capture web|commit|rss|meeting|file` → 1 file markdown + frontmatter trong `00_Inbox/`. **Một
inbox duy nhất, bất biến** — không phân loại sớm (phân loại là việc của tầng wiki, làm sau bằng LLM).

### 3.3. `office.py` — trích text tài liệu văn phòng
`.docx/.xlsx/.pptx` bằng **stdlib** (`zipfile` + XML), `.pdf` bằng `pypdf` (cần `--extra pdf`). 0
dep nặng cho định dạng phổ biến.

### 3.4. `radar/` — Tech-Radar 2 lớp, tích hợp zero-loss
> Package 6 module (tách 2026-09-18 từ `radar.py`, `radar.X` không đổi): `feeds` (crawl/lọc) →
> `notes` (parse/2 lớp/tích hợp chi tiết) → `trends` (term/decay) → `links` (relink/prune) → `topics`
> (khớp chủ đề ổn định, dedupe/merge) → `pipeline` (`synthesize_notes`).

Pipeline: **`crawl`** (0 LLM, hút RSS/Atom công khai — hợp pháp, $0, **không scrape HTML thẳng**; lọc
tin SÁT NGÀY + CHỈ AI/IT qua `_is_relevant`; dedup bằng ledger `.radar_seen.json`) → **`enrich`**
(tin ngắn → fetch lại trang gốc) → **`notes`** (Gemini gom): mỗi chủ đề thành **2 lớp**:
- `Radar — X` (TÓM TẮT: chắt lọc Điểm chính) ↔ `Radar — X (chi tiết)` (KHO tích luỹ đầy đủ).
- **Chủ đề ổn định định danh** (`_match_existing_topic`, cosine) → chống phình/trùng.
- **Tích hợp zero-loss** (`_integrate_detail`): cập nhật thì GỘP mới-vào-cũ; guard WiCER-lite —
  bản gộp ngắn bất thường (< 0.9× cũ) → giữ NGUYÊN cũ + nối phần mới (union) → **không mất fact**.
- **Roll-archive** (`_roll_detail_archive`, mới): detail vượt 16k ký tự → dời phần CŨ sang
  `… — lưu trữ (chi tiết).md` (status archived), giữ đuôi gần + link cấu trúc. Zero-loss.
- **Decay** (`Bảng tin nổi cộm` giảm theo tuổi; chủ đề nguội >60 ngày → archived) + **TỪ KHOÁ →
  aliases** (nền cho cascade wikilink) + `dedupe`/`merge` (gộp chủ đề trùng) + `relink` (dọn link
  LLM tự bịa → `[[raw-slug]]` thật, [3.11](#311-provenance-relink)).
> **Nguồn:** crawl lịch sự (fetch song song có kiểm soát, retry-backoff, nghỉ giữa fetch) học từ
> **MediaCrawler** (mã nguồn mở). "Topic document cập-nhật-được theo thời gian" ≈ *Infini Memory*
> (SOTA bộ nhớ, theo tài liệu dự án).

### 3.5. `wiki/` ★ — trái tim hệ thống
Package 14 module (tách 2026-09-18 từ `wiki.py` 4.6k dòng; `from secondbrain import wiki` + `wiki.X`
không đổi): `text` · `privacy` · `templates` · `base` → `pages` → `ledger` → `retrieval` → `persona` →
`memory` → `ingestion` → `consolidation` → `maintenance` → `answering` → `multihop`. Theo chức năng:

#### 3.5.1. INGEST + WiCER
`ingest()` đọc 1 nguồn raw → LLM **phân rã thành 1 HOẶC NHIỀU trang** liên kết chéo
(`_compile_prompt`): 1 trang concept chính + trang cho mỗi entity con đáng có. Karpathy: *"một
nguồn chạm 10–15 trang wiki"*. TÍCH HỢP (không chép), gắn `> ⚠️ Mâu thuẫn:` nếu trái claim cũ.
Ledger hash → **idempotent** (nguồn không đổi thì không recompile → tiết kiệm token).

**WiCER** (`--verify`, opt-in) chống mất fact: `_probe_question` → `_judge_answerable` (chấm 1–5) →
nếu <3 thì `_diagnose_lost` **pin** fact rơi vào prompt → tổng hợp lại (≤2 vòng).
> **Nguồn:** blind-compile **mất 53–60% fact** → WiCER phục hồi ~80% *(theo tài liệu dự án: arXiv
> 2605.07068)*. Đây là *self-verification có mục tiêu* (probe đúng fact rồi pin lại).

#### 3.5.2. SEARCH — hybrid nhiều tín hiệu (0 LLM)
`search()`: `base = 0.5·cosine + 0.5·BM25 + 0.20·title_bonus + 0.10·recency + 0.15·PPR`, rồi
tuỳ chọn re-rank top-20. **Guard 0-khớp-chữ**: trang BM25=cosine=0 bị loại (recency/PPR/title
không kéo trang lạc đề lên) — chốt precision. Tokenizer lọc **stopword tiếng Việt** + **bigram CJK**
(tiếng Nhật không dấu cách). Offline/lỗi → fallback BM25-only, không sập.
> **Nguồn:** **BM25** = Okapi BM25 (**Robertson & Spärck Jones**), k1=1.5/b=0.75. Fusion **thắng RRF**
> đo trên HotpotQA + XQuAD-vi (`docs/eval/bench-public.md`) → giữ công thức bằng SỐ, không theo mốt.
> RRF = Reciprocal Rank Fusion (**Cormack et al.**) làm baseline so sánh.

#### 3.5.3. PPR — trí nhớ LIÊN TƯỞNG trên đồ thị `[[link]]`
`_assoc_graph` + `_ppr`: lấy top-8 hit làm **seed**, chạy **Personalized PageRank** (power
iteration, α=0.15) trên đồ thị `[[link]]` 2 chiều **sẵn có** → trang được các hit đầu trỏ tới nhiều
sẽ nổi lên (+0.15 vào base). Bắt quan hệ "A liên quan B vì cùng được C trỏ tới" **không cần LLM**.
> **Nguồn:** **HippoRAG / HippoRAG-2** (hippocampal indexing) — tái dùng đồ thị `[[link]]` thay vì
> xây knowledge graph riêng như GraphRAG. Thuật toán nền: **PageRank** (Page & Brin). A/B: recall@8
> 80.0%=80.0% (bật/tắt) — thêm tín hiệu không hại.

#### 3.5.4. MULTI-HOP — compositional retrieval + BANDIT
`answer_multihop → _traverse → _bandit_pick`: câu A→B→đáp án cần **đi qua nhiều trang**. Chọn chiến
lược (search-first vs browse-first) → seed frontier → mỗi bước chọn trang bằng **bandit**
(`reward = relevance − 0.25·max_sim_đã_đọc + 0.1·UCB`) → đọc → đi theo `[[link]]` RA (bridge hop
kế) → **sufficiency** (LLM chấm "đủ chưa?" ≥4 → dừng sớm) → dừng khi đủ / hết `Tmax=15` /
`patience=3`. Thoái lui an toàn: thiếu embedding → FIFO; LLM lỗi → traverse tiếp.
> **Nguồn:** compositional multi-hop = LLM-Wiki SOTA *(theo tài liệu dự án: arXiv 2605.25480)*;
> **bandit frontier** relevance×diversity + UCB *(arXiv 2510.18633)*. A/B: bandit ≥ FIFO, độ trùng
> trang đọc **thấp hơn** (0.572<0.582) — `docs/eval/multihop-report.md`. **Điều chỉnh vượt bài
> gốc:** đổi phạt-trùng dạng NHÂN → TRỪ NHẸ (W=0.25) vì 2 trang liên quan đúng-cả-hai bị mất −25pp.

#### 3.5.5. RERANKER — cross-encoder (opt-in)
`SB_RERANKER=1`: re-score cửa sổ top-20 bằng cross-encoder đọc **cả query lẫn doc trong một lượt**.
Mặc định TẮT (+2–4s/câu CPU; CE thiên tiếng Anh → VI/JA đã bão hoà). Lỗi/offline → giữ thứ tự hybrid.
> **Nguồn:** cross-encoder `Xenova/ms-marco-MiniLM-L-6-v2` (huấn luyện trên **MS MARCO**). Số đo:
> HotpotQA **81→91% hit@1**, **77→83.2% recall@5** (`docs/eval/bench-rerank-hotpot.md`).

#### 3.5.6. Các luồng phụ trong `wiki/` (`answering.py`, `templates.py`, `memory.py`)
`answer()` (trả lời theo **mẫu báo cáo** auto-detect: qa/news/deepdive/daily/compare/decision +
**chat/study/research/plan** cho web) · `summarize_dialogue()` (nén hồi quy hội thoại, [Phần 4.4]) ·
`persona` (hồ sơ chủ nhân → tiêm vào mọi câu trả lời) · `dream` (nightly weak-tie + nguồn quên +
coverage) · `lint` (orphan/broken/stale/mâu thuẫn/thiếu-alias) · `index` · `measure` · `archive`.

### 3.6. `wikilink.py` — cascade auto-wikilink PRECISION-FIRST (rẻ trước, đắt sau)
- **T0 (0 LLM):** **Aho–Corasick** khớp title + `aliases` (đa ngữ VN/JP/EN). Mask
  code/frontmatter/link **giữ offset**; boundary `\p{L}` (Latin cạnh CJK/kana VẪN nối 'GPTは' nhưng
  'GPTX' không; full-width ＧＰＴ↔GPT gập 1:1); CJK longest-match; first-occurrence → 1 candidate:
  auto-link. ≥2 (nhập nhằng) → T1.
- **T1 (0 API):** margin-rule — cosine ngữ cảnh vs profile từng candidate; top1≥0.82 & margin≥0.03
  → link; ≥0.60 → **gray** (đẩy `link-review.md` chờ duyệt); dưới → bỏ.
- **Semantic gate** (radar): cosine(ngữ-cảnh ↔ trang) ≥ 0.50 mới nối; offline → KHÔNG link.
> **Nguồn:** **Aho–Corasick** (Aho & Corasick, 1975) khớp đa-mẫu tuyến tính. Precision-first có
> kiểm soát chi phí (đa số link ở T0 miễn phí). T2 (LLM/**GLiNER** NER) là hướng mở rộng chưa hiện thực.

### 3.7. `linking.py` — gợi ý note liên quan (cosine, 0 LLM)
`sb link <note>` — auto-link theo cosine giữa các note (khác `wikilink` nối trong-thân-trang). Nền
cho panel "Liên quan" ở web khi trang chưa có backlink.

### 3.8. `errorbook.py` — sổ lỗi tự-tiến-hoá (evolvability)
Khác `lint` (phát hiện 1 lần), Error Book **giữ sổ lỗi bền** ở `_meta/.error_book.jsonl` và biến
mỗi lỗi LẶP thành **luật ngôn ngữ tự nhiên nhét vào prompt ingest lần sau** (constraint injection)
→ LLM ngừng lặp lỗi. Taxonomy **7 loại**: `dangling_link · incomplete_page · malformed_ref ·
unseen_overwrite · index_inconsistency · unsupported_fact · cross_page_contradiction`. Vòng đời
`discover → constrain → inject → verify → close` (0 LLM ở lõi). Layer-1 autofix (rebuild index) +
Layer-2 fact-check (opt-in).
> **Nguồn:** *evolvability / constraint injection từ error book* = LLM-Wiki SOTA *(theo tài liệu dự
> án: arXiv 2605.25480)*; ablation bài gốc **+3.4…4.0 F1**.

### 3.9. `concepts.py` — tự xây trang khái niệm cho radar
LLM: concept/entity tái xuất trong radar mà CHƯA có trang → tự tra (từ tin radar + kiến thức, KHÔNG
web) → trang ĐẦY ĐỦ ở vault cá nhân (type=concept, draft) + STUB trỏ `obsidian://` ở radar. "Không
biết thì tự xây, có rồi thì link tới."

### 3.10. `eval.py` — chứng minh bằng SỐ
`eval qa` (recall@k k∈{1,3,5,8} của đường production `query_context`, 0 LLM, trên bản sao vault) ·
`eval ragas` (`ragas_eval.py`: chấm CÂU TRẢ LỜI — answer_rate, faithfulness, answer relevancy + trần
đo được, context precision/recall) · `eval bench` (HotpotQA + XQuAD-vi + JSQuAD-ja, ablation 5–6
arm **cùng stack** với `wiki.search`) · `eval multihop` (bandit vs FIFO) · `golden` (LLM nháp).
Baseline naive-RAG A1 (+ `--full`/noise) đã gỡ 2026-09-18 sau khi chứng minh xong (số cũ trong git history).
Tăng tốc scoring numpy (`_bm25_prep` 1 lần/corpus): **58.6s→1.7s = 35×**, parity với bản cũ.
> **Nguồn dữ liệu:** **HotpotQA** (đa-hop EN), **XQuAD-vi** (Google), **JSQuAD-ja** — bộ chuẩn công
> khai. Kỷ luật "đo trước, tin sau": mọi quyết định kiến trúc có A/B đứng sau (`docs/eval/*`).

### 3.11. Provenance / relink
`_relink_inline_sources` + `relink_pages`: LLM khi gom tin **tự bịa** `[[Tin 28]]`/`[[arXiv:ID]]`
→ deterministic map về `[[raw-slug]]` thật (số→file theo digest; arXiv→note chứa ID; không map→bỏ
link). **Sửa tại nguồn** (nightly hết đẻ link gãy): radar-vault broken **17→0**.

### 3.12. `web_bridge.py` — cầu nối engine ↔ web
Worker JSON-line qua stdin/stdout (`--serve`): mỗi lệnh (`ask`/`search`/`pages`/`page`/`new_note`/
`save_raw`/`append_note`/`summarize`/`capture`/`ingest`/`status`…) map sang hàm engine. **Guard ghi
file:** `new_note`/`save_raw`/`append_note` chỉ ghi trong `Daily/` + `Notes/` (chặn traversal +
chặn `_Wiki`/`00_Inbox`). `new_note` daily idempotent; note thường thêm hậu tố `(2)`,`(3)` để KHÔNG
đè. `append_note` = collector gom phát hiện vào note ổn định theo ngày.

### 3.13. `setup.py` — wizard cài đặt 1 lệnh (giết rào cản non-tech)
`sb setup`: chọn AI + dán key → ghi `.env` · tải model embedding · **MERGE** MCP config (KHÔNG đè
server khác) · cài Obsidian + Claude Desktop (winget, hỏi trước) + mở vault · tạo shortcut desktop
"🧠 Bộ Não". Bootstrap: `CAI-DAT.bat` → `scripts/install.ps1` (tự cài uv → sync → setup).

### 3.14. Multi-AI routing (`llm.py` + `config.py`)
`task="compile"` (nặng: ingest/persona/answer/verify → Claude) · `task="cheap"` (batch rẻ: radar
gom tin, chat nhanh → Gemini Flash) · `task="privacy"` (note nhạy cảm/offline → Ollama local) ·
`task="default"`. Rỗng ⇒ rơi `llm_model`; mọi task qua `SB_LLM_FALLBACK` chain.
> **Nguồn:** cost-first + privacy-first có cấu trúc. MCP là mặt phẳng đa-client (Claude Code /
> Cursor / Antigravity cùng đọc-ghi 1 vault).

### 3.15. `cli.py` · `mcp_server.py`
`cli.py` = Typer (mọi lệnh `sb …`). `mcp_server.py` = bọc engine cho MCP (xem [Phần 5]).

---

## Phần 4 — Mặt tiền Web (`web/`) — Control Panel Next.js

### 4.1. Kiến trúc
- **Next.js 15 App Router + React 19**, bind `127.0.0.1:8765` (không phơi mạng).
- **Worker Python thường trực** (`lib/engine.ts`): giữ 1 tiến trình `web_bridge --serve` sống trên
  `globalThis.__sbWorker` (sống sót HMR) → **trả giá khởi động (uv-resolve + import litellm + load
  model ~10–15s) đúng 1 lần**; call sau chỉ tốn việc thật (search ~0.2s). Timeout → giết worker để
  respawn sạch. Đây là tối ưu độ trễ quan trọng nhất của web.
- **15 API route** (`app/api/*`) → `lib/api.ts` (client) → `runBridge()` → worker → engine.
- **i18n VI/EN/JA** (`lib/i18n.ts` flat dict + `t(key, vars)`); theme sáng/tối.

### 4.2. Bản đồ UI (`app/page.tsx` + `app/ui/*`)
| Vùng | Component | Chức năng |
|---|---|---|
| Sidebar trái | `page.tsx` | Chuyển vault · nav · **danh sách note kéo-giãn được** (nhớ `--side-w`) · **drawer + backdrop** ở màn hẹp · nút **＋ Tạo mới** (7 loại + nguồn) |
| Trò chuyện | `ChatPanel.tsx` | Chat 3-tầng trí nhớ + **chế độ** + **peek link** + **lưu phát hiện** ([4.4](#44-chatpaneltsx--trò-chuyện-có-trí-nhớ)) |
| Xem nhanh | `PeekPanel.tsx` | Bấm `[[link]]` trong chat → slide-over đọc nhanh, không rời chat; đi tiếp link lồng nhau; "Mở đầy đủ" |
| Tạo/sửa note | `QuickAdd.tsx` + `Modal.tsx` | Menu 7 loại + nguồn → tạo từ mẫu → editor trong modal (textarea + Lưu + link Obsidian) |
| Đọc trang | `Reader.tsx` + `RightPane.tsx` | Render markdown; outline; **backlink** hoặc (0 backlink → `search` "Liên quan") |
| Đồ thị | `GraphView.tsx` | Graph `[[link]]` |
| Radar/Tools/Status | `RadarPanel`/`ToolsPanel`/`StatusPanel` | Tin radar · lệnh bảo trì · sức khoẻ wiki |
| Điều hướng nhanh | `QuickSwitcher.tsx` | Ctrl+K mở nhanh trang |

### 4.3. Hệ thống note (phủ mọi ca)
`lib/noteTypes.ts` — **7 loại**: basic (ghi nhanh) · daily · idea · task · meeting · study ·
research; `NEEDS_TITLE` cho meeting/study/research. Tạo được **cả từ sidebar lẫn header** → note
sinh từ mẫu (`_Templates/`) vào `Daily/YYYY-MM-DD.md` (idempotent) hoặc `Notes/YYYY-MM-DD <tựa>.md`
(không đè). Mẫu ở [`vault/_Templates/`](../vault/_Templates/); quy trình vận hành ở vault doc
*"Hướng dẫn — Vận hành note hằng ngày"*.

### 4.4. `ChatPanel.tsx` — Trò chuyện có TRÍ NHỚ

**Trí nhớ hội thoại 3 TẦNG** (thay "nhớ 6 tin gần nhất" — cửa sổ trượt cứng là cách yếu nhất vì
QUÊN HẲN phần cũ):
1. **Tầng 1 — Verbatim gần** (working memory): giữ NGUYÊN VĂN ~6 tin gần nhất.
   > **Nguồn:** *"Verbatim Chunks Beat Extracted Artifacts"* *(theo tài liệu dự án: arXiv 2601.00821)*.
2. **Tầng 2 — Tóm tắt hồi quy** (episodic): lượt CŨ tràn cửa sổ → nén dồn vào 1 bản tóm tắt bền
   (`summarize_dialogue`, chạy **async** model rẻ) → **token bounded mà KHÔNG quên**.
   > **Nguồn:** *recursive summarization* *(theo tài liệu dự án: arXiv 2308.15022)*.
3. **Tầng 3 — Vault = trí nhớ dài hạn xuyên phiên**: câu trả lời giá trị → lưu wiki → phiên sau
   truy hồi lại như mọi kiến thức.
   > **Nguồn:** ≈ **MemoRAG** global-memory-guided RAG (arXiv **2409.05591**).

Gửi LLM mỗi lượt = `[tóm tắt tầng 2] + [verbatim tầng 1] + [trang vault truy hồi]` — nhỏ, bounded.
**Rẻ + nhanh:** chat dùng model rẻ (`task="cheap"`) + mẫu súc tích `_TEMPLATE_CHAT` (≤5 câu) → cắt
OUTPUT token (nút thắt độ trễ). Đo thực: **6k→~700 ký tự**, độ trễ ấm **~19s→~6s**.

> **Vì sao KHÔNG dùng nén KV-cache / recurrent memory:** hai nhóm SOTA đó tác động **KV cache nội
> bộ / kiến trúc model** → cần tự-host/tự-train. Dự án gọi **API đóng** (Gemini/Claude) nên chúng
> **lạc tuyến**; chỉ hưởng gián tiếp qua **prompt caching** của nhà cung cấp. Quyết định + đối
> chiếu AtomMem/Infini Memory/Mandol/RaMem/MemoRAG với thành phần đã có: vault doc
> *"Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)"*.

**Chế độ chat** (định hình câu trả lời): 💬 Trò chuyện · 📚 Học · 🔬 Nghiên cứu · 🗺️ Kế hoạch (mỗi
mode → template riêng trong `wiki.py`). **Lưu phát hiện**: nút 💾 dồn Q&A vào note gom theo ngày
(`Notes/YYYY-MM-DD Nghiên cứu.md` — `append_note` collector). **UI hội thoại dài**: câu hỏi gần nhất
**dính (sticky)** khi cuộn, trả lời full-width, nút copy + scroll-to-bottom.

**Hai chế độ nâng cao OPT-IN (toggle ở ô nhập, mặc định TẮT — bật khi cần, chấp nhận chậm hơn):**
| Toggle | Bật gì | Khi nào dùng | Nguồn |
|---|---|---|---|
| 🔎 **Đa bước** | `answer_multihop` — compositional retrieval: search→read→đi theo `[[link]]`→sufficiency→replan (dùng model mạnh `compile`, có `history` để hiểu câu tiếp nối) | Câu **bắc cầu** A→B→đáp án; câu cần tổng hợp nhiều trang | LLM-Wiki SOTA *(arXiv 2605.25480)* + bandit *(2510.18633)* |
| 🎯 **Chính xác cao** | `rerank=True` — cross-encoder re-score cửa sổ top-20 (thread qua `answer`→`query_context`→`search`, và qua `_traverse` khi kết hợp Đa bước) | Câu **tiếng Anh** cần độ chính xác cao (VI/JA đã bão hoà) | CE MS MARCO — HotpotQA 81→91% hit@1 |
> Hai toggle **kết hợp được** (đa bước + rerank ở seed frontier). Cả hai có **thoái-lui an toàn**:
> thiếu model/offline → giữ nguyên thứ tự hybrid / rơi FIFO, không sập. Đây là hiện thực đúng yêu
> cầu "chế độ tốt thì cho người dùng option bật ở web UI" — mặc định TẮT để không cộng độ trễ cho
> mọi câu, bật một chạm khi câu hỏi thực sự cần.

---

## Phần 5 — MCP (đa-client) & multi-AI

`mcp_server.py` phơi **các MCP tool** (mỗi vault 1 server): `read_brain` · `reflect_to_brain` ·
`save_learning` · `list_notes` · `wiki_ingest` · `wiki_query` · `wiki_ask` · `wiki_read` ·
`wiki_save` · `wiki_update` · `wiki_supersede` · `wiki_lint` · `wiki_dream` · `conjecture_brief` · `conjecture_save` · `radar_focus` · `radar_focus_feedback` · `capture_from_url` ·
`capture_file`.

**Điểm thiết kế:**
- **Tự nhận diện vault** (mô tả tool): `tech-radar`='tin công nghệ mới' vs `secondbrain`='kiến thức
  cá nhân' → agent chọn đúng server.
- **`wiki_read` = compositional multi-hop**: đọc full trang + `[[link]]` RA để agent ĐI THEO qua
  nhiều trang (LLM-Wiki SOTA).
- **Memory evolution** (`wiki_save`/`wiki_update`/`wiki_supersede`) trả `decision` (add/update/noop)
  + `auto_linked` + `review_neighbors` (lan toả).
  > **Nguồn:** **Mem0** (ADD/UPDATE/DELETE/NOOP) + **A-MEM** (agentic memory, tiến hoá kiểu
  > Zettelkasten). Bổ sung không ghi đè; claim sai → `## Đã thay thế (lịch sử)` (giữ "vì sao").
- **Nhồi `report_template`** cho câu hỏi báo cáo → client nào cũng "chịu dùng mẫu".

---

## Phần 6 — Cài đặt & vận hành cho người non-tech

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Cài lần đầu | `CAI-DAT.bat` → `scripts/install.ps1` → `sb setup` | 1 việc tay duy nhất; tự cài uv → sync → wizard |
| Dùng hằng ngày | shortcut **🧠 Bộ Não** hoặc chat MCP | KHÔNG terminal sau khi cài |
| Web | `scripts/start-web.ps1` / `npm run dev` | localhost:8765 |
| Tự động đêm | `scripts/nightly.ps1` (crawl→notes→prune-links→concepts→dream) + `schedule-nightly.ps1` (Task Scheduler 02:00) | radar tự cập nhật |
| Sao lưu/đồng bộ | `scripts/backup.ps1` (git commit+push) | vault là thư mục Git |

---

## Phần 7 — Kiểm chứng bằng số (tóm tắt `docs/eval/`)

| Báo cáo | Kết luận chính |
|---|---|
| `report.md` | A2 compiled-wiki **95.7%** recall@8 vs A1 naive-RAG **34.8%** (gap = paradigm) |
| `noise-verification.md` | Nhồi nhiễu trùng: A1 tụt −20pp, A2 phẳng |
| `bench-public.md` | Hybrid **thắng RRF** (Hotpot 77% vs 74% recall@5; XQuAD-vi MRR 0.973) |
| `bench-embeddinggemma.md` | Gemma-300M thắng mpnet+Qwen3 EN+JA (dense EN 74.5→91.0) → thành mặc định |
| `bench-qwen3.md` | Qwen3 chất tốt (dense 83.0 hit@1) nhưng CPU 3.5× chậm → opt-in |
| `bench-rerank-hotpot.md` | Reranker Hotpot 81→91% hit@1 → opt-in (chậm + thiên EN) |
| `multihop-report.md` | Bandit ≥ FIFO, độ trùng đọc thấp hơn (0.572<0.582) |

---

## Phần 8 — Kiểm thử (~400 test) — bản đồ

25 file test phủ mọi module (thêm 2026-09: `test_ragas_eval`, `test_repair`, `test_cli`): `test_embeddings` (định tuyến Gemma onnxruntime vs fastembed) ·
`test_privacy_judge` (quét secret/PII Luhn) · `test_wiki` (81 ca: ingest/search/multihop/chat/
summarize) · `test_wikilink` (T0/T1, mask giữ-offset, boundary VN, CJK longest-match) ·
`test_japanese` (mọi ca tiếng Nhật) · `test_errorbook` (7 loại lỗi + constraint injection) ·
`test_multihop` (bandit/sufficiency/budget) · `test_eval` (recall đường production + bench) ·
`test_radar` (2 lớp/decay/zero-loss/roll-archive) · `test_concepts` · `test_web_bridge` (new_note
idempotent/no-overwrite, save_raw guard, append collector) · `test_setup` (.env/MCP merge
không-đè/shortcut) · `test_integration_memory` (vòng đời E2E) · `test_capture`/`office`/`llm`/
`linking`/`vault_io`/`mcp_server`.

---

## Phần 9 — Bảo mật & guardrails

- ⛔ KHÔNG commit `.env`/API key (quét trước mỗi push).
- ⛔ **LLM chỉ ghi `_Wiki/`.** Không sửa/xoá note raw (`00_Inbox`…) khi chưa hỏi. Web chỉ ghi
  `Daily/` + `Notes/` (guard chặn traversal + `_Wiki`/`00_Inbox`).
- ⚠️ Note nhạy cảm → `is_sensitive_note` quét secret + PII (Luhn+tiền-tố+hình-dạng thẻ) → loại khỏi
  retrieval/persona; route `task=privacy` chạy model local.
- ✅ `pytest && ruff check` trước khi báo "done"; mỗi module mới có test.
- Chi tiết: [`docs/SECURITY_POLICY.md`](SECURITY_POLICY.md).

---

## Phần 10 — Vòng đời tri thức (trùng / nhiễu / cũ / cập nhật / tách)

Năm câu hỏi vận hành, mỗi cái có cơ chế:
| Tình huống | Cơ chế | Ở đâu |
|---|---|---|
| **2 thông tin gần trùng** | hợp nhất lúc ingest; `wiki dedupe`/`radar dedupe` (cosine) → `merge`/`rename` | `wiki/memory.py`/`radar/topics.py` |
| **Nhiễu nhiều** | `_is_relevant` lọc AI/IT; `deprioritize_noise` đẩy meta xuống cuối | `radar/feeds.py`/MCP |
| **Thông tin cũ** | recency prior + decay + `archive` (loại khỏi retrieval, giữ lịch sử) | `wiki.search`/`radar` |
| **Cập nhật vs tạo mới** | `wiki_update` (bổ sung) / `wiki_supersede` (thay-có-lịch-sử) thay vì trùng | MCP |
| **1 lĩnh vực quá nhiều tin** | radar 2 lớp (tóm tắt↔chi tiết) + `_roll_detail_archive` (16k → tách lưu trữ) | `radar/notes.py` |
> Chi tiết + nguồn (Infini Memory / temporal decay): vault doc *"Bản đồ — Vòng đời tri thức"*.

---

## Phần 11 — Bức tranh tổng: vì sao tổ hợp này "hơn"

| Chiều | RAG cổ điển | GraphRAG/Neo4j | **Dự án này (LLM-Wiki)** |
|---|---|---|---|
| Tổ chức tri thức | chunk phẳng | graph riêng, nặng | **wiki markdown + `[[link]]`** |
| Chi phí query | LLM mỗi lần | LLM + graph query | **0 LLM để search** |
| Hạ tầng | vector DB | Neo4j + vector DB | **0 vector DB, 0 Neo4j** |
| Đa-hop | kém | tốt (đắt) | **traverse `[[link]]` + bandit (rẻ, có số)** |
| Chống mất fact | — | — | **WiCER + Error Book (tiến hoá)** |
| Chống nhiễu trùng | −20pp | — | **phẳng (hợp nhất lúc ingest)** |
| Provenance | chunk rời | node | **`[[slug]]` về raw, truy từng ý** |
| Chạy CPU | có | khó | **có — 91% hit@1 (reranker), 0 GPU** |

**Luận điểm cốt lõi:** dự án không phát minh 1 thuật toán mới, mà **tổ hợp đúng** các pattern SOTA
2026 (LLM-Wiki compile-once · WiCER · Error Book evolvability · HippoRAG-2 PPR · bandit multi-hop ·
cross-encoder rerank · Mem0/A-MEM memory · 3-tier conversation memory) trên nền **nhẹ, offline-first,
cost-first, đo-được** — mỗi lựa chọn có A/B đứng sau, kể cả hướng đã **loại bằng số** (RRF thua
fusion; Qwen3 chậm; KV-cache/recurrent lạc tuyến với API model).

---

## Phần 12 — Bảng nguồn tham khảo tổng hợp

| # | Ý tưởng / thành phần | Nguồn | Loại |
|---|---|---|---|
| 1 | LLM-Wiki (biên dịch một lần) | Andrej Karpathy — gist *"LLM Wiki"* | công trình có thật |
| 2 | Memex — external associative memory | Vannevar Bush, *As We May Think*, 1945 | có thật |
| 3 | Zettelkasten (atomic + link) | Niklas Luhmann | có thật |
| 4 | PARA / Building a Second Brain | Tiago Forte | có thật |
| 5 | BM25 (Okapi) | Robertson & Spärck Jones | có thật |
| 6 | RRF (fusion baseline) | Cormack, Clarke & Büttcher | có thật |
| 7 | PageRank | Page & Brin | có thật |
| 8 | Personalized PageRank cho retrieval | HippoRAG / HippoRAG-2 (hippocampal indexing) | có thật |
| 9 | Aho–Corasick (khớp đa-mẫu) | Aho & Corasick, 1975 | có thật |
| 10 | EmbeddingGemma-300M | Google (`onnx-community/embeddinggemma-300m-ONNX`) | mô hình có thật |
| 11 | mpnet đa ngữ | Microsoft / sentence-transformers | có thật |
| 12 | Qwen3-Embedding-0.6B | Alibaba (`electroglyph/…onnx`) | có thật |
| 13 | Cross-encoder reranker | `Xenova/ms-marco-MiniLM-L-6-v2` (MS MARCO) | có thật |
| 14 | Mem0 (add/update/delete/noop) | Mem0 | có thật |
| 15 | A-MEM (agentic memory) | A-MEM | có thật |
| 16 | MemoRAG (global-memory-guided) | arXiv 2409.05591 | có thật |
| 17 | Recursive summarization | arXiv 2308.15022 | có thật |
| 18 | HotpotQA / XQuAD-vi / JSQuAD-ja | bộ chuẩn công khai | có thật |
| 19 | MediaCrawler (crawl lịch sự) | mã nguồn mở | có thật |
| 20 | GLiNER (NER cho T2, chưa hiện thực) | GLiNER | có thật |
| 21 | WiCER (mất fact khi compile) — Huerta | arXiv 2605.07068 | **có thật · đã ingest** |
| 22 | Retrieval as Reasoning (Self-Evolving Agent-Native Retrieval) | arXiv 2605.25480 | **có thật · đã ingest** |
| 23 | Query Decomposition for RAG (bandit exploration/exploitation) | arXiv 2510.18633 | **có thật · đã ingest** |
| 24 | HippoRAG · Matryoshka · Chain-of-Verification | 2405.14831 · 2205.13147 · 2309.11495 | **có thật · đã ingest** |
| 25 | Online WiCER (Streaming) · Latent Context Compilation · LCLM | 2606.09877 · 2602.21221 · 2606.09659 | **có thật · đã ingest** |

> **Cập nhật 2026-07-24:** mục 21–25 KHÔNG còn là "tham chiếu suông" — **8 paper đã tải PDF về `00_Inbox` và
> ingest thật vào vault** (trang khái niệm cross-link, vd [[WiCER (Wiki-memory Compile, Evaluate, Refine)]],
> [[Online WiCER]]). Bản nháp trước gọi vài mã là "future-dated" — SAI, đã sửa. Mục 1–20 vẫn là công trình/mô
> hình/bộ dữ liệu có thật, kiểm chứng độc lập được.

---

## Phần 13 — Việc còn mở (đã cân nhắc, không chặn hoàn thành)

Đều là **tuỳ chọn nâng cao**, có thoái-lui an toàn khi tắt:
- **Reranker** + **Đa bước (multihop)** — nay **đã có toggle web** (🎯 Chính xác cao · 🔎 Đa bước,
  [Phần 4.4](#44-chatpaneltsx--trò-chuyện-có-trí-nhớ)); vẫn mặc định TẮT để không cộng độ trễ cho
  mọi câu. Env `SB_RERANKER=1` vẫn bật toàn cục cho CLI/MCP.
- **T2 auto-wikilink** (LLM/GLiNER) — hướng mở rộng, chưa hiện thực (T0/T1 đã đủ precision).
- **Turn-retrieval** (embed từng lượt chat) + **streaming token** — nâng cấp hội thoại rất dài.
- **Cảnh báo tư vấn (không phải lỗi):** vault còn 9 orphan + 23 trang thiếu-alias; radar 13 orphan.
  `sb wiki dream` + backfill alias xử lý dần; **không ảnh hưởng broken link (=0)**.

---

## Phần 14 — Bản đồ nhanh: phần → file → tài liệu sâu

| Phần | File chính | Đào sâu |
|---|---|---|
| Ingest + WiCER | `wiki/ingestion.py` | KIEN-TRUC §2 |
| Search hybrid + PPR | `wiki/retrieval.py` | KIEN-TRUC §4–5 |
| Multi-hop + bandit | `wiki/multihop.py` | KIEN-TRUC §6 |
| Reranker | `embeddings.py`,`wiki/retrieval.py` | KIEN-TRUC §7 |
| Cascade wikilink | `wikilink.py` | KIEN-TRUC §8 |
| Radar 2 lớp + relink | `radar/` (pipeline · notes · links) | KIEN-TRUC §9–10 |
| Error Book | `errorbook.py` | KIEN-TRUC §3 |
| Multi-AI routing | `llm.py`,`config.py` | KIEN-TRUC §12 |
| Eval | `eval.py`,`ragas_eval.py` | KIEN-TRUC §13, `docs/eval/*` |
| Embeddings hạ tầng | `embeddings.py` | KIEN-TRUC §14 |
| Web Control Panel | `web/` | Phần 4 (tài liệu này) |
| Trí nhớ hội thoại | `ChatPanel.tsx`,`wiki.summarize_dialogue` | vault *"Trí nhớ hội thoại"* |
| Note system | `noteTypes.ts`,`web_bridge.py` | vault *"Vận hành note hằng ngày"* |
| MCP đa-client | `mcp_server.py` | `docs/mcp-setup.md`, `docs/cach-su-dung-da-client.md` |
| Cài đặt non-tech | `setup.py`,`scripts/install.ps1` | `docs/huong-dan-don-gian.md` |

---

*Tài liệu này là bản đồ tổng. Cập nhật khi thêm module/luồng mới. Số đo trích `docs/eval/*` —
đo trên dữ liệu thật, 0 LLM ở lõi.*
