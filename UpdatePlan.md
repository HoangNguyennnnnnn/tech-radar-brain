# KẾ HOẠCH DỰ ÁN: SECOND BRAIN CÁ NHÂN (Antigravity + Obsidian)

> **Theme 02: セカンドブレイン構築 / Xây dựng Bộ não thứ hai**
> Phiên bản: 1.0 — 2026-07-10 · Loại: PoC 6 tuần · Người thực hiện: 1 dev + 1 reviewer
> Tài liệu này là bản kế hoạch triển khai đầy đủ, viết cho người trực tiếp code.

---

## Mục lục

1. [Mục tiêu & giả thuyết](#1-mục-tiêu--giả-thuyết)
2. [Tóm tắt khảo sát SOTA & quyết định kiến trúc](#2-tóm-tắt-khảo-sát-sota--quyết-định-kiến-trúc)
3. [Kiến trúc hệ thống](#3-kiến-trúc-hệ-thống)
4. [Tech stack đầy đủ](#4-tech-stack-đầy-đủ)
5. [Đặc tả dữ liệu & định dạng file](#5-đặc-tả-dữ-liệu--định-dạng-file)
6. [Module auto-wikilink (cascade 3 tầng)](#6-module-auto-wikilink-cascade-3-tầng)
7. [Đặc tả từng script](#7-đặc-tả-từng-script)
8. [Vận hành với Antigravity](#8-vận-hành-với-antigravity)
9. [Bảo mật & quản trị rủi ro](#9-bảo-mật--quản-trị-rủi-ro)
10. [Kế hoạch kiểm chứng](#10-kế-hoạch-kiểm-chứng)
11. [Lộ trình 6 tuần](#11-lộ-trình-6-tuần)
12. [Sản phẩm bàn giao](#12-sản-phẩm-bàn-giao)
13. [Điểm cần chốt trước khi bắt đầu](#13-điểm-cần-chốt-trước-khi-bắt-đầu)
14. [Phụ lục: tham số mặc định & tài liệu tham khảo](#14-phụ-lục)

---

## 1. Mục tiêu & giả thuyết

### 1.1 Vấn đề

AI hiện học từ dữ liệu công khai nhưng **không nắm thông tin cục bộ/cá nhân** (quyết định nội bộ, ngữ cảnh dự án, sở thích, lịch sử làm việc). Nếu xây được một "Bộ não thứ hai" (Second Brain) chứa các thông tin này và cho AI truy cập đúng cách, tốc độ phán đoán và ra quyết định sẽ tăng — tiến tới **"AI của anh/chị [Tên]"**.

### 1.2 Mục tiêu PoC (6 tuần)

Kiểm chứng bằng số liệu rằng một vault Obsidian được Antigravity agent tự động **chưng cất (compile/distill)**, **gắn wikilink** và **bảo trì (lint)** sẽ:

- (a) trả lời câu hỏi cá nhân/cục bộ chính xác hơn hẳn LLM không có memory;
- (b) chống chịu được dữ liệu dư thừa (redundant/noisy data);
- (c) vận hành với chi phí token thấp, có thể duy trì lâu dài.

### 1.3 Ba giả thuyết

| ID | Giả thuyết | Cơ sở |
|----|-----------|-------|
| **H1** | Có Second Brain → chất lượng trả lời câu hỏi cục bộ vượt xa LLM thường | Personalization qua non-parametric memory là hướng SOTA hiện tại |
| **H2** | Kiến trúc **compiled wiki** vượt **naive RAG** ở câu hỏi multi-hop và temporal | Naive RAG không tích lũy tri thức, mỗi query phải tái tổ hợp từ đầu |
| **H3** | Thông tin dư thừa làm hệ suy giảm; **consolidation** khôi phục phần lớn | Hiện tượng **context rot**: nghiên cứu của Chroma trên 18 frontier model cho thấy tất cả đều kém đi khi input dài; **lost in the middle** (Liu et al.): độ chính xác theo vị trí thông tin có dạng chữ U, giảm >30% khi thông tin nằm giữa context; chỉ 1 distractor đã đủ làm model lệch hướng |

**Hệ quả thiết kế xuyên suốt:** *chưng cất trước, nạp có chọn lọc sau* — không bao giờ đổ thô dữ liệu vào context window.

### 1.4 Định nghĩa "AI của anh X"

Gồm 4 thành phần: (1) kho tri thức cá nhân đã chưng cất; (2) cơ chế cập nhật liên tục; (3) hồ sơ persona/preferences tường minh (`about-me.md`, style guide); (4) retrieval đúng ngữ cảnh tại thời điểm hỏi.

**KHÔNG fine-tune model** ở giai đoạn này:

- Continual fine-tuning tốn kém, dễ **catastrophic forgetting**, khó cập nhật khi thông tin đổi.
- RAG/memory (non-parametric) cập nhật tri thức tại thời điểm inference, không đụng tham số model.
- Vault Markdown là tài sản **portable**: đổi model/vendor (Gemini → Claude → local LLM) vẫn dùng nguyên.

---

## 2. Tóm tắt khảo sát SOTA & quyết định kiến trúc

| Trường phái | Đại diện | Điểm chính | Vai trò trong dự án |
|---|---|---|---|
| Naive/Hybrid RAG | chunk + embedding + vector search | Không tích lũy: mỗi câu hỏi phải tái tổ hợp từ đầu; 50 biên bản cùng nhắc 1 deadline → 50 chunk trùng lặp cùng tồn tại trong index | Chỉ làm **baseline** thí nghiệm (A1) |
| Graph-augmented RAG | **HippoRAG 2** (ICML 2025), GraphRAG, LightRAG | Knowledge graph + Personalized PageRank; cải thiện ~7% associative tasks so với embedding SOTA; indexing rẻ hơn GraphRAG | Mượn ý tưởng: **graph traversal qua wikilink** (1-hop) ở tầng retrieval |
| Memory layer | **Mem0**, **Zep/Graphiti**, **Letta** | Mem0: quyết định **ADD/UPDATE/DELETE/NOOP** khi ghi; Zep: fact có **validity window** theo thời gian (63,8% LongMemEval so với 49,0% của Mem0); Letta: **sleep-time compute** chạy nền; consolidation kiểu này đã loại được 57,9% observation dư thừa trên luồng dữ liệu event thực | Mượn: **consolidation lúc ghi** + **lint chạy nền** |
| **Compiled Wiki** | **Karpathy LLM Wiki** (4/2026) | LLM đọc nguồn mới → tích hợp vào wiki bền vững: cập nhật trang entity, flag mâu thuẫn, tri thức "compile 1 lần, giữ luôn mới"; triết lý: *Obsidian là IDE, LLM là programmer, wiki là codebase*; case thực tế "Farzapedia": 2.500 ghi chú cá nhân → bách khoa 400 bài có backlink | **Xương sống kiến trúc** — khớp hoàn hảo với Obsidian + Antigravity |

**Quyết định:** Compiled Wiki làm khung → cắm **consolidation** (Mem0-style) vào bước ghi → cắm **graph-hop** (HippoRAG-style) vào bước đọc → **cascade routing** (rẻ trước, đắt sau) cho module linking.

---

## 3. Kiến trúc hệ thống

### 3.1 Luồng tổng thể (5 layer)

```
NGUỒN ──► L0 CAPTURE ──► L1 COMPILE ──► L2 RETRIEVE ──► L3 ANSWER
(meeting,   raw/          (Antigravity    (agentic +      (trích dẫn
 web clip,   append-only,   agent:          hybrid          [[trang]],
 PDF, daily  bất biến)      extract →       BM25+vector,    file-back
 note)                      consolidate →   graph 1-hop,    vào queries/)
                            link → index)   top-k budget)
                                 ▲
                                 │
                        LM MAINTAIN (lint hàng tuần:
                        mâu thuẫn / orphan / stale → archive/)
```

### 3.2 Cây thư mục vault

```
vault/
├── AGENTS.md                # hành vi agent — Antigravity đọc từ gốc vault
├── SCHEMA.md                # quy tắc đặt tên, template, luật cập nhật
├── index.md                 # mục lục: mỗi trang wiki 1 dòng tóm tắt
├── log.md                   # nhật ký thao tác agent (append-only)
├── link-review.md           # hàng chờ duyệt link mơ hồ + entity mới
├── about-me.md              # hồ sơ persona/preferences (thành phần "AI của anh X")
│
├── raw/                     # L0 — NGUỒN THÔ BẤT BIẾN (agent chỉ đọc)
│   ├── meetings/            # transcript, biên bản họp
│   ├── clippings/           # web clip (Obsidian Web Clipper)
│   ├── papers/              # PDF đã convert Markdown
│   └── daily/               # Daily Notes
│
├── wiki/                    # L1 — TRI THỨC ĐÃ CHƯNG CẤT (agent sở hữu)
│   ├── people/              # trang người
│   ├── projects/            # trang dự án
│   ├── concepts/            # trang khái niệm
│   ├── decisions/           # trang quyết định (ADR-style)
│   └── queries/             # câu trả lời giá trị ghi ngược lại
│
├── archive/                 # tri thức hết hiệu lực (loại khỏi retrieval mặc định)
├── secret/                  # NGOÀI phạm vi agent (ignore rules — xem §9)
│
├── _templates/              # template 3 loại: meeting / study / research
├── _scripts/                # công cụ Python đơn mục đích (xem §7)
│   ├── config.toml
│   └── *.py
├── _data/                   # index sinh tự động (KHÔNG commit nội dung nhạy cảm)
│   ├── aliases.json
│   ├── aho.pkl
│   ├── embeddings.db
│   ├── gray_queue.jsonl
│   └── blocklist.txt
└── reports/                 # báo cáo lint + eval
```

### 3.3 Mô tả từng layer

**L0 — Capture.** Mọi nguồn đổ vào `raw/` **append-only** (không bao giờ sửa — đây là "single source of truth"). Template chuẩn hóa qua YAML frontmatter (đặc tả §5.1). Web → Markdown bằng Obsidian Web Clipper; PDF → Markdown bằng script (§7.10).

**L1 — Compile (trái tim hệ thống).** Antigravity chạy khi có file mới trong `raw/` hoặc batch mỗi tối, theo 6 bước:

1. Trích **atomic facts + entities** từ nguồn mới.
2. Tìm note hiện có tương tự (keyword qua alias index + semantic qua embeddings).
3. Ra quyết định **consolidation**: `ADD` (chưa có trang tương đương) / `UPDATE` (bổ sung trang có sẵn) / `ARCHIVE` (thông tin cũ bị thay thế → chuyển archive, ghi `superseded_by`) / `NOOP` (đã có, bỏ qua). **Đây là chốt chặn dư thừa số 1.**
4. Viết/cập nhật trang wiki, gắn tag + `[[wikilink]]` (module §6).
5. Cập nhật `index.md` + `log.md`.
6. Mâu thuẫn → **flag kèm ngày, KHÔNG ghi đè im lặng** → đưa vào `link-review.md`.

**L2 — Retrieve.** Ưu tiên **agentic search**: agent đọc `index.md` → chọn trang → lần theo wikilink 1-hop → chỉ nạp trang cần thiết (progressive disclosure — chốt chặn dư thừa số 3). Khi vault vượt ~500–1.000 note: bổ sung hybrid BM25 + vector local, rerank, **top-k = 5–8**. Filter: loại `archive/`, loại fact có `superseded_by`.

**L3 — Answer & file-back.** Trả lời kèm trích dẫn `[[trang]]`. Tổng hợp giá trị (so sánh sâu, phân tích khó tái tạo) ghi vào `wiki/queries/` — nguồn đo trực tiếp cho KPI *tỷ lệ tái sử dụng kiến thức* (知識の再利用率).

**LM — Maintain (lint hàng tuần).** Quét: mâu thuẫn chưa xử lý, trang mồ côi (không có inbound link), broken link, note quá hạn `review_by` → chuyển `archive/`. An toàn vận hành: **Git rollback + approval gate** — thay đổi lớn phải trình diff cho người duyệt trước khi apply.

---

## 4. Tech stack đầy đủ

### 4.1 Nền tảng & công cụ chính

| Công cụ | Phiên bản | Vai trò | Ghi chú |
|---|---|---|---|
| **Obsidian** | mới nhất (free) | Viewer/editor cho vault Markdown, graph view | Chỉ là "IDE" — mọi logic nằm ở agent + scripts |
| **Obsidian Web Clipper** | extension chính chủ | Clip web page → file `.md` + ảnh local vào `raw/clippings/` | Plugin duy nhất bắt buộc; các plugin khác phải qua audit (§9) |
| **Google Antigravity** | bản hiện hành | Agentic IDE — orchestrator toàn hệ; đọc `AGENTS.md` ở gốc vault; gọi scripts qua CLI `uv run` | Model: **Gemini Pro** (compile/lint — tác vụ suy luận), **Gemini Flash** (tầng T2 linking, paraphrase — tác vụ rẻ). Dùng bản model mới nhất khả dụng trong Antigravity |
| **Git** | ≥ 2.40 | Version control toàn vault — rollback khi agent sửa/xóa sai; mọi thay đổi tự động là diff duyệt được | `.gitignore`: `_data/embeddings.db`, cache model |
| **uv** | mới nhất | Quản lý môi trường + package Python (thay pip/venv) | Cách ly môi trường, tái lập được khi debug |
| **Python** | ≥ 3.11 | Ngôn ngữ cho toàn bộ `_scripts/` | Không cần GPU |

### 4.2 Thư viện Python theo module

| Nhóm | Package | Vai trò | Ghi chú triển khai |
|---|---|---|---|
| **T0 — dictionary matching** | `pyahocorasick` | Aho-Corasick automaton (C extension), quét toàn văn bản **O(n)** tìm alias | Hoạt động trên chuỗi ký tự thô → OK với CJK không cần tách từ |
| | `python-frontmatter` | Đọc/ghi YAML frontmatter | Dùng ở hầu hết scripts |
| | `regex` | Boundary check bằng Unicode property `\p{L}`, `\p{N}` | Module `re` chuẩn KHÔNG hỗ trợ `\p{...}` — bắt buộc dùng `regex` |
| **T1 — embeddings** | `sentence-transformers` | Chạy embedding model local | |
| | Model: `intfloat/multilingual-e5-small` | Embedding đa ngôn ngữ **khởi điểm** (~470MB, 384-dim, nhanh trên CPU) | **Bắt buộc prefix**: `"query: ..."` cho câu hỏi/context, `"passage: ..."` cho profile trang. Quên prefix → điểm cosine sai lệch |
| | Model nâng cấp: `BAAI/bge-m3` | Đa ngôn ngữ 100+ lang, 1024-dim, chất lượng cao hơn (~2.3GB) | Không cần prefix; chuyển sang khi eval cho thấy e5-small thiếu chất lượng |
| | `numpy` | Brute-force cosine similarity — vault vài nghìn trang thì < 10ms, **chưa cần vector DB** | Chuẩn hóa L2 rồi dot product |
| | `sqlite3` (stdlib) | Lưu profile embeddings (schema §5.4), cập nhật incremental theo mtime | |
| **NER — entity mới** | `gliner` | Zero-shot NER, model < 500M params, chạy CPU; định nghĩa entity type bằng mô tả tự nhiên | Model: `urchade/gliner_multi-v2.1` (multilingual). Labels tiếng Anh ngắn: `person, project name, software tool, organization, technical concept` |
| **Hybrid retrieval (khi scale)** | `bm25s` | BM25 thuần Python + scipy, rất nhanh | Bật khi vault > ~500–1.000 note |
| | `fugashi` + `unidic-lite` | Tokenize tiếng Nhật cho BM25 | Chỉ cần cho BM25; Aho-Corasick và embedding KHÔNG cần |
| **PDF → Markdown** | `pymupdf4llm` | Convert PDF → MD nhanh, nhẹ — **mặc định** | |
| | `marker-pdf` (tùy chọn) | Chất lượng cao cho paper phức tạp (bảng, công thức) — nặng | Cài riêng khi cần |
| **T2 — LLM** | `google-genai` | SDK gọi Gemini API cho batch disambiguation (phương án B) | Phương án A (ưu tiên): để Antigravity agent tự gọi model — không cần API key riêng |
| **Eval** | `ragas` | Metrics: context precision/recall, faithfulness, answer relevancy/correctness | Thay thế: `deepeval` (pytest-style) nếu muốn gate CI |
| | `polars` | Xử lý bảng kết quả eval, xuất báo cáo | Hoặc `pandas` tùy quen |
| **CLI & tiện ích** | `typer`, `rich` | CLI có help + output đẹp cho mọi script | |
| | `orjson`, `pyyaml` | JSON nhanh, đọc config | |
| | `watchdog` (tùy chọn) | File watcher tự trigger khi `raw/` có file mới | Mặc định PoC: chạy **batch** cho đơn giản |
| | `pytest` | Unit test cho masking/boundary/margin rule | |

### 4.3 Lệnh dựng môi trường

```bash
cd vault/_scripts
uv init --python 3.11 .
uv add pyahocorasick python-frontmatter regex sentence-transformers numpy \
       gliner bm25s pymupdf4llm google-genai typer rich orjson pyyaml \
       ragas polars pytest

# Tùy chọn (cài khi cần):
uv add fugashi unidic-lite        # tokenize tiếng Nhật cho BM25
uv add marker-pdf                 # PDF phức tạp
uv add faiss-cpu                  # khi > 20k chunks
uv add watchdog deepeval          # watcher / eval kiểu pytest
```

### 4.4 Lộ trình scale-up (CHƯA dùng trong PoC — chỉ kích hoạt khi đạt điều kiện §6.5)

| Công nghệ | Là gì | Khi nào dùng |
|---|---|---|
| **XTR + WARP** (`github.com/jlscheerer/xtr-warp`) | Multi-vector late-interaction retrieval engine (họ ColBERT); WARP giảm 41× latency so với XTR gốc, 171ms đơn luồng CPU trên corpus ~2,4 triệu passage, index nhỏ hơn 2–4× | KB > ~50–100k chunks (team-scale) HOẶC recall T1 kém trên mention diễn đạt lệch xa title (long-tail paraphrase) |
| **MUVERA** | Nén multi-vector về fixed single-vector rồi rerank — benchmark ghi nhận ~0,54ms/query so với 73ms của PLAID | Cùng điều kiện trên, ưu tiên nếu muốn hạ tầng đơn giản hơn WARP |
| **VectorChord** (Postgres) | MaxSim trong Postgres, mượn kỹ thuật ước lượng của WARP | Khi muốn KB nằm trong database thay vì file index |
| **ReFinED** | Entity linker hiệu năng cao link ra Wikipedia/Wikidata | Khi cần link khái niệm công khai ra KB ngoài (không dùng REL — đã bị ReFinED/GENRE vượt ở khâu disambiguation) |

---

## 5. Đặc tả dữ liệu & định dạng file

### 5.1 YAML frontmatter chuẩn (mọi trang wiki + raw)

```yaml
---
type: meeting | study | research | entity | concept | decision | daily
title: "QuickBite — kiến trúc supply chain"
date: 2026-07-10
source: raw/meetings/2026-07-09-quickbite.md   # trang wiki trỏ về nguồn gốc
project: quickbite
people: [Nguyen Van A, Tanaka Kenji]
tags: [supply-chain, optimization]
aliases: [QuickBite SC, QBサプライチェーン, chuỗi cung ứng QuickBite]  # ĐỦ 3 NGÔN NGỮ
summary: "Một dòng tóm tắt — dùng làm profile embedding và dòng index.md."
status: active | draft | superseded
superseded_by: ""                # đường dẫn trang thay thế (nếu có)
review_by: 2026-10-01            # quá hạn → lint đề xuất archive
---
```

Quy tắc: `summary` **bắt buộc** cho trang wiki (T1 linking và index.md phụ thuộc vào nó). `aliases` khai đủ biến thể Nhật–Việt–Anh — đây là cách rẻ nhất để đa ngôn ngữ hóa T0 mà không cần model.

### 5.2 `_data/aliases.json` (sinh bởi `build_alias_index.py`)

```json
{
  "second brain":      ["wiki/concepts/second-brain.md"],
  "bộ não thứ hai":    ["wiki/concepts/second-brain.md"],
  "第二の脳":           ["wiki/concepts/second-brain.md"],
  "sb":                ["wiki/concepts/second-brain.md", "wiki/projects/sb-dashboard.md"]
}
```

Key = alias đã **normalize** (NFC + casefold + strip). Value = danh sách trang (≥ 2 phần tử → mention nhập nhằng → T1 xử lý).

### 5.3 `_data/gray_queue.jsonl` (case chờ T2)

```json
{"note":"raw/meetings/2026-07-09.md","span":[1204,1206],"mention":"SB","context":"...triển khai SB cho team vào Q3...","candidates":[{"page":"wiki/concepts/second-brain.md","score":0.83},{"page":"wiki/projects/sb-dashboard.md","score":0.81}],"ts":"2026-07-10T09:12:00"}
```

### 5.4 `_data/embeddings.db` (SQLite)

```sql
CREATE TABLE pages (
  page_id TEXT PRIMARY KEY,   -- đường dẫn tương đối, vd wiki/projects/quickbite.md
  mtime   REAL,               -- để cập nhật incremental
  profile TEXT,               -- văn bản đã embed: title + summary + tags
  dim     INTEGER,
  vec     BLOB                -- float32 bytes, đã chuẩn hóa L2
);
```

### 5.5 `log.md` (append-only, agent + scripts cùng ghi)

```
- 2026-07-10T21:03 [compile] raw/meetings/2026-07-09.md → UPDATE wiki/projects/quickbite.md (+2 facts, 1 contradiction flagged)
- 2026-07-10T21:04 [link]    wiki/projects/quickbite.md → +5 links (T0: 4, T1: 1), 1 gray
- 2026-07-12T08:00 [lint]    2 orphan pages, 1 stale (review_by quá hạn) → reports/lint-2026-07-12.md
```

### 5.6 `link-review.md` (hàng chờ người duyệt)

```markdown
## Ambiguous links (cần chọn)
- [ ] `raw/meetings/2026-07-09.md` @1204 — "SB" → (a) [[second-brain]] 0.83 · (b) [[sb-dashboard]] 0.81 · (c) bỏ qua

## New entities (đề xuất tạo trang)
- [ ] "Nguyễn Thị B" (person, xuất hiện 3 lần trong 2 notes) → tạo wiki/people/nguyen-thi-b.md?

## Contradictions (compile phát hiện)
- [ ] [[quickbite]]: deadline "2026-09-15" (nguồn 07-09) ↔ "2026-08-30" (nguồn 06-20)
```

### 5.7 `_scripts/config.toml`

```toml
[paths]
vault = ".."
wiki_dirs = ["wiki"]
raw_dirs = ["raw"]
exclude = ["secret", "archive", "_data", "_scripts", "_templates", "reports"]

[embedding]
model = "intfloat/multilingual-e5-small"   # đổi "BAAI/bge-m3" khi nâng cấp
query_prefix = "query: "                    # e5 bắt buộc; bge-m3 → để rỗng
passage_prefix = "passage: "

[linking]
tau_auto  = 0.82   # T1: cosine tối thiểu để auto-link (hiệu chỉnh trên golden set!)
delta     = 0.03   # T1: khoảng cách top1 - top2 tối thiểu
tau_floor = 0.60   # dưới ngưỡng này → bỏ qua, không đẩy T2
max_links_per_note   = 25
link_first_occurrence_only = true
skip_headings = true

[t2]
provider   = "antigravity"        # hoặc "genai" (gọi API trực tiếp)
model      = "gemini-flash-latest"
batch_size = 10                   # số case / 1 request
min_confidence = 0.8              # dưới ngưỡng → link-review.md

[gliner]
model  = "urchade/gliner_multi-v2.1"
labels = ["person", "project name", "software tool", "organization", "technical concept"]
threshold = 0.5

[related]
top_k = 4
min_score = 0.50

[retrieval]
top_k = 8
hybrid_enabled_above_notes = 500   # bật BM25+vector khi vault vượt ngưỡng
```

> **Lưu ý về ngưỡng:** cosine của e5-small thường dồn vào dải hẹp 0.75–0.90 (do prefix training), nên **margin `delta` quan trọng hơn ngưỡng tuyệt đối**. Giá trị trong file chỉ là điểm khởi đầu — Tuần 4 hiệu chỉnh trên golden set (§10.2). Đổi sang bge-m3 thì dải điểm khác hẳn, phải hiệu chỉnh lại.

---

## 6. Module auto-wikilink (cascade 3 tầng)

### 6.1 Định vị bài toán

Đây là **internal wikification** — link mention vào vài nghìn trang nội bộ, KHÔNG phải entity linking Wikipedia-scale (6,5 triệu entity). Khung 3 giai đoạn kinh điển của entity linking (mention detection → candidate generation → entity disambiguation, như REL của Radboud) vẫn đúng, nhưng ở scale vault: **candidate generation bằng alias table gần như giải quyết trọn**, và XTR+WARP (retrieval engine cho corpus hàng triệu passage) là **thừa** — brute-force embedding trên vài nghìn trang chạy < 10ms. Kiến trúc chọn: **cascade routing** "rẻ trước, đắt sau" (xu hướng SOTA 2025: candidate rẻ + router, chỉ đẩy case khó cho LLM).

Ba bài toán con:

- **(A)** Mention → trang đã tồn tại (precision cực cao — link sai làm ô nhiễm graph, đầu độc retrieval phía trên)
- **(B)** Gợi ý note liên quan (note-level, recall khá là được, sai vô hại vì chỉ là gợi ý)
- **(C)** Phát hiện entity chưa có trang → đề xuất tạo (vòng lặp nuôi wiki)

### 6.2 Tầng T0 — Dictionary matching (chi phí ≈ 0, kỳ vọng xử lý 70–85%)

**Thuật toán:**

1. Load automaton từ `_data/aho.pkl` (build sẵn bởi §7.1).
2. Đọc note, **mask vùng cấm** (thay bằng ký tự placeholder cùng độ dài để giữ offset):
   - YAML frontmatter (`^---\n ... \n---`)
   - fenced code block ``` ``` và inline code `` ` ``
   - wikilink sẵn có `[[...]]`, markdown link `[...](...)`
   - URL `https?://\S+`
   - dòng heading `#...` (theo `skip_headings`)
3. Quét Aho-Corasick trên văn bản đã normalize (NFC + casefold) → danh sách match `(start, end, alias)`.
4. **Boundary check** theo script của ký tự:
   - Match toàn Latin (gồm tiếng Việt có dấu): ký tự liền trước/sau **không** thuộc `[\p{L}\p{N}_]` (dùng package `regex`).
   - Match chứa CJK: bỏ boundary check (tiếng Nhật không có khoảng trắng), chỉ áp **longest-match** khi các match chồng lấn.
5. Lọc: blocklist (`_data/blocklist.txt` — từ quá chung), chỉ giữ **occurrence đầu tiên** của mỗi target, cap `max_links_per_note`.
6. Mention khớp **đúng 1 candidate** → auto-link `[[page|văn bản gốc]]` (giữ nguyên hoa/thường/dấu của văn bản gốc). Khớp ≥ 2 → chuyển T1.

### 6.3 Tầng T1 — Local ML (0 API, ~ms, kỳ vọng xử lý 10–20%)

**Disambiguation:** với mention nhập nhằng, lấy context window ±1 câu (~200 ký tự) quanh mention → embed (nhớ prefix `query: `) → cosine với **profile embedding** các candidate (đã cache trong `embeddings.db`, prefix `passage: `). Luật margin:

```python
if top1 >= tau_auto and (top1 - top2) >= delta:
    auto_link(best)
elif top1 >= tau_floor:
    gray_queue.append(case)      # chờ T2
else:
    skip()                        # không đủ tin cậy, bỏ qua
```

**New-entity detection (bài toán C):** chạy GLiNER trên phần văn bản KHÔNG khớp alias nào, với labels trong config. Mention được GLiNER bắt + không có trong alias index → ghi vào `link-review.md § New entities` (kèm số lần xuất hiện). GLiNER là model zero-shot NER chạy CPU, cho phép mô tả entity type bằng ngôn ngữ tự nhiên — không cần train.

**Related notes (bài toán B):** embedding cấp note (dùng `summary` + đoạn đầu) → kNN top `related.top_k` với `min_score` → chèn/refresh giữa cặp marker để idempotent:

```markdown
<!-- related:start -->
## Liên quan
- [[wiki/projects/wsyz-supply-chain]] (0.78)
<!-- related:end -->
```

### 6.4 Tầng T2 — LLM vùng xám (kỳ vọng 5–10% mention)

Gom `gray_queue.jsonl` theo batch (10 case/request) gửi **Gemini Flash**. Prompt trả JSON:

```
Với mỗi case: mention + 1-2 câu context + 2-4 candidate (title, summary 1 dòng).
Trả về JSON: [{"id": ..., "choice": "<page_id hoặc none>", "confidence": 0.0-1.0}]
Chỉ chọn khi chắc chắn; không chắc → "none".
```

`confidence ≥ min_confidence` → apply (qua diff); ngược lại → `link-review.md`. Log token usage vào `log.md`. Chi phí ước tính: note ~800 từ có ~15 vị trí link → chỉ ~1 case chạm T2 ≈ 150–300 token — **rẻ hơn phương án LLM-only (đưa cả note + danh sách trang cho LLM gắn link, 2.000–4.000 token/note) cỡ 10–30 lần**, đồng thời precision kiểm soát được bằng threshold thay vì phó mặc model.

### 6.5 Guardrails & điều kiện nâng cấp

- **Precision-first:** mục tiêu P ≥ 0,97 cho link auto-insert; recall tổng ≥ 0,8 (phần thiếu nằm ở review queue, không mất).
- **Dry-run mặc định:** mọi lần chạy sinh **unified diff**, chỉ ghi khi có cờ `--apply` (khớp approval gate + Git rollback của §3.3).
- **Idempotent:** chạy lại không link chồng, không nhân đôi section Liên quan.
- **Nâng cấp T1 → late-interaction retrieval (XTR+WARP / MUVERA)** chỉ khi MỘT trong ba: (1) KB > ~50–100k chunks; (2) đo được recall T1 < 0,7 trên tập mention paraphrase; (3) cần engine thống nhất cho cả search + linking.

---

## 7. Đặc tả từng script (`_scripts/`)

Nguyên tắc chung (học từ pattern vận hành Antigravity thực tế): **mỗi script một nhiệm vụ duy nhất**, agent quyết định cách phối hợp chúng thành workflow. Mọi script dùng `typer` (có `--help`), đọc `config.toml`, ghi log ra `log.md`.

### 7.1 `build_alias_index.py`

| | |
|---|---|
| Mục đích | Xây alias index cho T0 |
| Input | Toàn bộ trang trong `wiki_dirs`: filename (title) + frontmatter `aliases` |
| Output | `_data/aliases.json` + `_data/aho.pkl` (automaton pickle) |
| Các bước | Quét trang → gom alias → normalize (NFC, casefold, strip) → phát hiện collision (1 alias → nhiều trang, giữ dạng list) → loại alias có trong `blocklist.txt` hoặc ngắn hơn `min_len` (mặc định 2 ký tự CJK / 3 ký tự Latin) → build `ahocorasick.Automaton` → serialize |
| CLI | `uv run build_alias_index.py [--min-len 3]` |
| Edge case | Alias trùng chính title trang khác → warning; alias là từ phổ biến → khuyến nghị thêm blocklist |

### 7.2 `embed_pages.py`

| | |
|---|---|
| Mục đích | Cache profile embedding cho T1 + related notes |
| Input | Trang wiki: `title + summary + tags` (ghép thành profile text, thêm `passage_prefix`) |
| Output | `_data/embeddings.db` (schema §5.4) |
| Các bước | So `mtime` với DB → chỉ embed trang mới/đổi (incremental) → encode bằng `sentence-transformers` → chuẩn hóa L2 → ghi BLOB float32. Trang bị xóa → xóa row |
| CLI | `uv run embed_pages.py [--rebuild]` |

### 7.3 `link_pass.py` — script lõi

| | |
|---|---|
| Mục đích | Chạy T0 + T1 trên một note (hoặc thư mục) |
| Input | Đường dẫn note; `aho.pkl`, `embeddings.db` |
| Output | Unified diff (stdout / `reports/`); với `--apply`: ghi file + append `log.md`; case mơ hồ → `_data/gray_queue.jsonl` |
| Các bước | (1) đọc note, mask vùng cấm giữ offset (§6.2 bước 2); (2) quét Aho-Corasick trên bản normalize; (3) boundary check theo script ký tự; (4) longest-match, first-occurrence, blocklist, cap; (5) 1-candidate → chèn link; ≥2 → margin rule (§6.3) → link / gray / skip; (6) GLiNER pass phần chưa match → new entities → `link-review.md`; (7) xuất diff |
| CLI | `uv run link_pass.py wiki/projects/quickbite.md [--apply] [--dir wiki/]` |
| Test bắt buộc | masking không lệch offset; không link trong code block; tiếng Việt có dấu match đúng biên từ; CJK longest-match; idempotent (chạy 2 lần = chạy 1 lần) |

### 7.4 `disambiguate_llm.py` — T2

| | |
|---|---|
| Mục đích | Giải case vùng xám bằng LLM rẻ |
| Input | `_data/gray_queue.jsonl` |
| Output | Diff các link được chọn (`confidence ≥ min_confidence`); case còn lại → `link-review.md`; token usage → `log.md` |
| Các bước | Gom batch 10 case → build prompt JSON (§6.4) → gọi provider (`antigravity`: in prompt cho agent thực thi / `genai`: gọi API `google-genai`) → parse JSON (strip code fence) → apply/route |
| CLI | `uv run disambiguate_llm.py [--dry-run]` |

### 7.5 `suggest_related.py`

| | |
|---|---|
| Mục đích | Bài toán B — mục "## Liên quan" |
| Input | Note đích + `embeddings.db` |
| Output | Diff chèn/refresh giữa `<!-- related:start/end -->` |
| Các bước | Embed profile note đích → cosine với toàn bộ trang (loại chính nó, loại `archive/`) → top-k ≥ `min_score` → render |
| CLI | `uv run suggest_related.py wiki/... [--apply]` |

### 7.6 `lint.py` — LM

| | |
|---|---|
| Mục đích | Health-check vault hàng tuần |
| Output | `reports/lint-YYYY-MM-DD.md` |
| Kiểm tra | (1) orphan pages — parse toàn bộ `[[wikilink]]`, trang không có inbound; (2) broken links — link trỏ trang không tồn tại; (3) stale — `review_by` quá hạn → đề xuất archive; (4) trang thiếu `summary`/`aliases`; (5) mâu thuẫn tồn đọng trong `link-review.md` quá 14 ngày; (6) thống kê: tổng trang, link, % trang có backlink (KPI reuse) |
| CLI | `uv run lint.py` |

### 7.7 `naive_rag.py` — baseline A1 cho eval

| | |
|---|---|
| Mục đích | Naive RAG làm đối chứng H2 |
| Các bước | Chunk `raw/` theo ~500 token (overlap 50) → embed → lưu bảng riêng trong `embeddings.db` → hàm `retrieve(query, k=8)` trả chunks; trả lời bằng cùng model với các arm khác |
| CLI | `uv run naive_rag.py index` · `uv run naive_rag.py ask "..."` |

### 7.8 `make_noise.py` — ablation H3

| | |
|---|---|
| Mục đích | Sinh vault nhiễu để đo dose-response |
| Các bước | Chọn ngẫu nhiên X% note trong `raw/` (X ∈ {20, 50, 100}) → paraphrase bằng Gemini Flash (giữ facts, đổi cách diễn đạt) → lưu thành note "trùng lặp mềm"; thêm k note lạc chủ đề (distractors) → xuất `vault-noisy-20/`, `-50/`, `-100/` |
| CLI | `uv run make_noise.py --levels 20,50,100 --distractors 30` |

### 7.9 `eval_linking.py` & `eval_qa.py`

| | `eval_linking.py` | `eval_qa.py` |
|---|---|---|
| Input | Golden set link (30–50 note gắn tay, format JSONL: note, spans, targets) | Golden set QA (60–100 câu JSONL: question, type, gold_answer, gold_notes) |
| Chạy | 4 config C1–C4 (§10.3) | 4 arm A0–A3 (§10.2) trên vault sạch + 3 mức nhiễu |
| Metrics | Mention-level Precision / Recall / F1 (exact span + target); coverage theo tầng; token & latency/note | Answer correctness (LLM-as-judge + human spot-check), faithfulness, context precision/recall, Recall@5 gold notes, abstention accuracy, latency p50/p95, token/query — tự động hóa qua `ragas` |
| Output | `reports/eval-linking.md` (bảng polars) | `reports/eval-qa.md` |

### 7.10 `ingest_pdf.py`

Wrapper mỏng quanh `pymupdf4llm`: `uv run ingest_pdf.py paper.pdf → raw/papers/paper.md` (+ frontmatter tự sinh: type, date, source). Cờ `--engine marker` cho paper phức tạp.

---

## 8. Vận hành với Antigravity

### 8.1 `AGENTS.md` — outline nội dung cần viết (đặt ở gốc vault)

1. **Vai trò:** agent là "librarian" của vault — compile, link, lint; KHÔNG sửa `raw/`, KHÔNG đọc `secret/`.
2. **Chu trình Ingest** (khi được yêu cầu xử lý nguồn mới): thực hiện 6 bước compile §3.3-L1; gọi `link_pass.py` sau khi viết trang; mọi thay đổi trình diff trước khi apply.
3. **Chu trình Query:** đọc `index.md` → chọn trang → lần wikilink 1-hop → trả lời có trích dẫn `[[trang]]`; câu trả lời giá trị → hỏi người dùng có file vào `wiki/queries/` không.
4. **Chu trình Lint** (hàng tuần): chạy `lint.py`, tóm tắt báo cáo, đề xuất hành động.
5. **Luật consolidation:** định nghĩa ADD/UPDATE/ARCHIVE/NOOP + ví dụ; mâu thuẫn → flag, không ghi đè.
6. **Luật an toàn:** thao tác phá hủy (xóa/di chuyển hàng loạt) phải được người xác nhận; mọi thao tác ghi `log.md`.
7. **Danh mục tools:** bảng script §7 + cú pháp gọi `uv run _scripts/<tên>.py`.

### 8.2 `SCHEMA.md` — outline

Quy tắc đặt tên file (`kebab-case`, không dấu, không khoảng trắng — vd `nguyen-thi-b.md`); cấu trúc thư mục §3.2; frontmatter chuẩn §5.1; template 3 loại (meeting/study/research) trong `_templates/`; quy ước ngôn ngữ (nội dung trang: VN hoặc JP theo người dùng chính, `aliases` luôn đủ 3 ngôn ngữ); luật cập nhật trang (UPDATE thêm mục "Cập nhật YYYY-MM-DD", không xóa lịch sử).

### 8.3 Lệnh vận hành mẫu (nói với agent)

```
"Xử lý transcript raw/meetings/2026-07-09-quickbite.md"   → chu trình Ingest
"Tuần này team quyết định gì về supply chain?"             → chu trình Query
"Chạy lint và tóm tắt cho tôi"                             → chu trình Lint
"Duyệt link-review.md, áp các mục tôi đã tick"             → apply review queue
```

---

## 9. Bảo mật & quản trị rủi ro (注意点)

| # | Rủi ro | Đối sách cụ thể |
|---|---|---|
| 1 | Lộ thông tin mật (機密情報) | `secret/` loại khỏi scope agent bằng ignore rules của Antigravity (vd `.aiexclude`/thiết lập tương đương) + loại khỏi `config.toml [paths].exclude`; dữ liệu nhạy cảm cao → vault tách riêng; không sync cloud khi chưa mã hóa |
| 2 | Consolidation làm hỏng memory — thao tác write/revise/delete do LLM sinh có thể bỏ sót, ghi sai hoặc chèn hallucination; lỗi đã lưu thành trạng thái bền vững | `raw/` bất biến là nguồn sự thật + Git rollback + approval gate (diff trước, apply sau) + audit `log.md` |
| 3 | Plugin bên thứ ba (プラグインのセキュリティ) | KHÔNG dùng plugin auto-linker/AI bên thứ ba; toàn bộ logic là script tự viết trong `_scripts/`; plugin giữ tối thiểu (Web Clipper chính chủ); plugin mới → audit source trước |
| 4 | Thông tin lỗi thời (陳腐化) | `review_by` + lint tuần + `superseded_by` + `archive/` loại khỏi retrieval |
| 5 | Link sai làm ô nhiễm graph | Precision-first (§6.5), dry-run diff, review queue, không auto-link dưới `tau_floor` |
| 6 | Context rot khi vault phình | Top-k budget 5–8, filter archive, agentic search ưu tiên trước hybrid, bật BM25+vector khi > 500 note |
| 7 | Chi phí phình (入力コスト) | Cascade routing (LLM chỉ vùng xám), batch T2, theo dõi token/note & token/query hàng tuần trong `log.md` |
| 8 | Mất dữ liệu do thao tác agent | Git commit tự động trước mỗi batch compile; backup vault định kỳ |

---

## 10. Kế hoạch kiểm chứng (連携・検証)

### 10.1 Golden set QA (60–100 câu, tự xây từ dữ liệu thật)

Theo taxonomy LongMemEval (benchmark chuẩn de facto cho memory), 5 loại — mỗi câu kèm `gold_answer` + `gold_notes`:

| Loại | Tỷ lệ | Ví dụ |
|---|---|---|
| Single-hop fact | 30% | "Deadline dự án QuickBite là ngày nào?" |
| Multi-hop (xuyên note) | 25% | "Quyết định về warehouse ở cuộc họp tháng 5 ảnh hưởng gì đến model AMPL đang dùng?" |
| Temporal | 15% | "Trước tháng 6 team dùng thư viện nào cho BM25?" |
| Knowledge-update | 15% | "Hiện tại embedding model đang dùng là gì?" (sau khi đã đổi e5 → bge-m3) |
| Abstention | 15% | Câu KHÔNG có trong vault — hệ phải trả lời "không có thông tin" thay vì bịa |

### 10.2 Bốn arm thí nghiệm QA

| Arm | Cấu hình | Kiểm chứng |
|---|---|---|
| A0 | LLM trần, không vault | Baseline H1 |
| A1 | Naive RAG (`naive_rag.py`: chunk 500 token từ `raw/`, top-8) | Baseline H2 |
| A2 | Compiled wiki + agentic retrieval | Kiến trúc chính |
| A3 | A2 + hybrid BM25/vector + graph 1-hop | Biến thể scale |

**Ablation H3 (dose-response):** chạy A1 và A2 trên `vault-noisy-20/50/100` (từ `make_noise.py`) → vẽ đường suy giảm correctness theo mức nhiễu. Kỳ vọng: A1 rơi mạnh (chunk trùng tràn top-k), A2 gần phẳng (consolidation đã dedup từ lúc ghi).

### 10.3 Bốn config thí nghiệm Linking

| Config | Cấu hình | Vai trò |
|---|---|---|
| C1 | T0 đơn thuần | Sàn chất lượng, chi phí 0 |
| C2 | T0 + T1 | Điểm cân bằng dự kiến |
| C3 | T0 + T1 + T2 (full cascade) | Kiến trúc chính |
| C4 | LLM-only (đưa cả note + danh sách trang cho LLM gắn link) | Trần chất lượng + trần chi phí |

Cắt lớp kết quả theo ngôn ngữ JP / VN / EN — dự đoán trước: tiếng Nhật cần bổ sung `aliases` nhiều nhất ở T0.

### 10.4 Bảng KPI (map với slide) & tiêu chí Go/No-Go

| KPI slide | Chỉ số đo | Mục tiêu |
|---|---|---|
| 回想検索の精度 (độ chính xác recall search) | Recall@5 gold notes; answer correctness | ≥ 0,85; ≥ 85% |
| 回想検索のスピード (tốc độ) | Latency p50/p95 mỗi query end-to-end | p95 ≤ 15s |
| 知識の再利用率 (tỷ lệ tái sử dụng) | % câu trả lời cite ≥1 note; % note mới có ≥1 backlink sau 2 tuần | ≥ 70%; ≥ 60% |
| 入力コストと効果 (cân bằng chi phí) | Token + phút / tài liệu ingest; token / query | Chốt ngưỡng sau baseline Tuần 4 |
| Chất lượng link | Precision auto-insert / Recall tổng / F1 | ≥ 0,97 / ≥ 0,8 / ≥ 0,9 |
| Chi phí link | Chi phí C3 so với C4 | ≤ 10% |
| Độ tin cậy | Faithfulness; abstention accuracy | ≥ 0,9; ≥ 80% |

**GO khi đủ 4 điều kiện:** (1) H1 — A2/A3 hơn A0 ≥ 30 điểm % correctness trên câu hỏi cục bộ; (2) H2 — A2 vượt A1 rõ rệt trên multi-hop + temporal; (3) H3 — suy giảm của A2 dưới nhiễu ≤ 1/3 mức suy giảm của A1; (4) Linking — C3 đạt F1 ≥ 0,9 với chi phí ≤ 10% C4. **Điều kiện phụ:** nếu recall T1 < 0,7 trên tập paraphrase → mở ablation bổ sung với XTR+WARP trước khi kết luận.

---

## 11. Lộ trình 6 tuần

| Tuần | Đầu việc | Script/Output |
|---|---|---|
| **1** | Dựng vault skeleton + Git + ignore rules; viết `SCHEMA.md`, `AGENTS.md`, 3 template; nạp 50–100 tài liệu thật vào `raw/` (dùng `ingest_pdf.py` cho PDF); khai `aliases` 3 ngôn ngữ cho ~50 entity quan trọng; dựng môi trường `uv` | Vault khởi tạo; `config.toml`; `ingest_pdf.py` |
| **2** | Chu trình Compile 6 bước chạy end-to-end trên Antigravity (consolidation ADD/UPDATE/ARCHIVE/NOOP); T0 hoàn chỉnh | `build_alias_index.py`, `link_pass.py` (T0) + unit tests |
| **3** | T1 (margin rule + GLiNER + related notes); retrieval agentic + chuẩn bị hybrid | `embed_pages.py`, `link_pass.py` (T1), `suggest_related.py`, `lint.py` |
| **4** | Dựng golden set QA (60–100 câu) + golden set linking (30–50 note); baseline A0/A1, C1/C4; T2; **hiệu chỉnh ngưỡng** `tau_auto`/`delta` trên golden set | `naive_rag.py`, `disambiguate_llm.py`, 2 golden sets |
| **5** | Chạy toàn bộ: A0–A3, C1–C4, noise ablation 20/50/100 | `make_noise.py`, `eval_linking.py`, `eval_qa.py` + số liệu thô |
| **6** | Báo cáo đo lường (効果測定レポート) + sơ đồ workflow + khuyến nghị Go/No-Go + điều kiện scale | `reports/final-report.md` + toàn bộ deliverables §12 |

**Nguồn lực:** 1 dev (~50–60% thời gian × 6 tuần) + reviewer duyệt `link-review.md` ~1–2h/tuần; Antigravity (Gemini Pro compile, Flash T2); máy thường, không GPU.

---

## 12. Sản phẩm bàn giao (成果物)

1. **Sample Vault** đã compile đầy đủ (`raw/` + `wiki/` + index/schema/log) — 構築済みサンプルVault
2. **Sơ đồ workflow vận hành** 5 layer + cascade linking — 運用ワークフロー図
3. **Bộ cấu hình**: `AGENTS.md`, `SCHEMA.md`, `config.toml`, 10 scripts, danh mục plugin đã audit — プラグイン設定ガイド
4. **Báo cáo đo lường** theo bộ KPI §10.4 kèm khuyến nghị Go/No-Go — 効果測定レポート
5. **Module auto-wikilink** tái sử dụng độc lập được (T0/T1/T2 + eval harness)

---

## 13. Điểm cần chốt trước khi bắt đầu

1. **Phạm vi nguồn đợt đầu:** chỉ meeting notes + tài liệu dự án, hay gồm cả email/chat log?
2. **Ngôn ngữ chính của trang wiki:** VN hay JP (đề xuất: theo người dùng chính; `aliases` luôn đủ 3 ngôn ngữ)?
3. **Quota/plan Antigravity hiện có** → quyết định tần suất compile (real-time watcher hay batch tối)?
4. **Ai duyệt `link-review.md` hàng tuần?**

---

## 14. Phụ lục

### 14.1 Bảng tham số mặc định (điểm khởi đầu — hiệu chỉnh Tuần 4)

| Tham số | Giá trị | Ghi chú |
|---|---|---|
| `tau_auto` / `delta` / `tau_floor` | 0.82 / 0.03 / 0.60 | Cho e5-small; đổi model → hiệu chỉnh lại |
| `t2.min_confidence` | 0.8 | Dưới → review queue |
| `related.top_k` / `min_score` | 4 / 0.50 | |
| `retrieval.top_k` | 8 | Context budget |
| Chunk naive RAG | 500 token, overlap 50 | Chỉ cho baseline A1 |
| GLiNER threshold | 0.5 | |
| Noise levels | 20 / 50 / 100% + 30 distractors | |

### 14.2 Tài liệu tham khảo chính

- Karpathy, A. — *LLM Wiki* (gist, 4/2026): `gist.github.com/karpathy/442a6bf555914893e9891c11519de94f`
- Chhikara et al. — *Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory* — arXiv:2504.19413 (cơ chế ADD/UPDATE/DELETE/NOOP)
- Rasmussen et al. — *Zep: A Temporal Knowledge Graph Architecture for Agent Memory* — arXiv:2501.13956 (validity windows)
- Gutiérrez et al. — *From RAG to Memory (HippoRAG 2)* — arXiv:2502.14802, ICML 2025 (KG + Personalized PageRank)
- Wu et al. — *LongMemEval* — arXiv:2410.10813 (taxonomy câu hỏi memory)
- Chroma Research — *Context Rot: How Increasing Input Tokens Impacts LLM Performance* (18 frontier models)
- Liu et al. — *Lost in the Middle* (đường chữ U theo vị trí thông tin)
- Scheerer et al. — *WARP: An Efficient Engine for Multi-Vector Retrieval* — arXiv:2501.17788, SIGIR 2025; repo `github.com/jlscheerer/xtr-warp`
- Lee et al. — *XTR: ConteXtualized Token Retriever* — NeurIPS 2023
- Zaratiana et al. — *GLiNER* — NAACL 2024; model `urchade/gliner_multi-v2.1`
- van Hulst et al. — *REL: An Entity Linker Standing on the Shoulders of Giants* — SIGIR 2020 (khung MD → CG → ED; không dùng trực tiếp)
- Ayoola et al. — *ReFinED* (entity linking hiệu năng cao ra Wikipedia/Wikidata — phương án tương lai)
- Ragas docs: `docs.ragas.io` — metrics context precision/recall, faithfulness
- Repo tham khảo pattern AGENTS.md cho Obsidian: `github.com/pbeens/obsidian-agents.md`

---

*Hết tài liệu — v1.0, 2026-07-10.*