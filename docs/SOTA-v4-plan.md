# SOTA Second Brain v4.0 — Kế hoạch nâng cấp

> Kế thừa [[SOTA Second Brain v3.0]] (trong vault) và [[SOTA LLM Wiki Architecture]].
> Khác v3.0: v4.0 **bám sát SOTA học thuật + sản phẩm thực (đã kiểm chứng web 2026-06-21)**,
> bỏ phần suy diễn/ảo giác, ưu tiên thứ **build được** trên ethos hiện tại: markdown-first,
> 0 hạ tầng, local, phát hiện bằng cosine (0 token) — LLM chỉ tổng hợp.

---

## 0. Nguồn SOTA đã crawl về `00_Inbox/` (đã kiểm chứng, KHÔNG ảo giác)

| Nguồn | Loại | Ý chính dùng cho v4.0 |
|---|---|---|
| **A-MEM: Agentic Memory for LLM Agents** — arXiv 2502.12110 | paper | Memory = mạng note kiểu Zettelkasten; note mới → **link tới note cũ liên quan** → **LLM cập nhật NGƯỢC nội dung+tag note cũ** để giữ nhất quán, hết mâu thuẫn |
| **Mem0: Production-Ready Long-Term Memory** — arXiv 2504.19413 | paper | Pipeline 2 pha extract→update; mỗi fact ra quyết định **ADD / UPDATE / DELETE / NOOP** thay vì chỉ thêm mới |
| **Hermes Agent** (Nous Research, 2/2026) — github.com/nousresearch/hermes-agent | sản phẩm | Self-improving loop: task ≥5 tool-call → **tự ghi 1 skill file**; memory bằng **SQLite FTS5** (~10ms / 10k+ doc); chạy nền $5 VPS / serverless; **có sẵn skill `research-llm-wiki`** |
| **nashsu/llm_wiki** — github.com/nashsu/llm_wiki | sản phẩm | "Personal KB builds itself" — desktop app cùng pattern; đối chiếu UX |
| Karpathy LLM Wiki gist (đã có trước) | gist | Pattern gốc — đã là nền của dự án |

> **Cảnh báo trung thực:** Một số trang vault hiện tại (Hermes Agent install script, `hermes-agent.org`,
> [[Automated AI Monetization]], [[Agentic Money Loops]], [[ECC (Agent Harness System)]],
> [[Gemini API Free Tier]] specifics) chứa **chi tiết CHƯA kiểm chứng / có dấu hiệu ảo giác** do ingest
> suy diễn. v4.0 coi đây là *giả thuyết*, không phải fact. Xem **Phase D — Hygiene**.

---

## 1. Định vị: ta đang ở đâu so với SOTA

| Năng lực SOTA | A-MEM | Mem0 | Hermes | Second Brain hôm nay |
|---|:--:|:--:|:--:|---|
| Compile 1 lần → wiki liên kết chéo | ✓ | – | ✓ | ✅ `wiki ingest` đa-trang |
| Phát hiện liên kết ẩn (weak-tie) | ✓ | graph | – | ✅ `wiki dream` (cosine, 0 LLM) |
| Gắn cờ mâu thuẫn | ✓ | ✓ | – | ✅ `> ⚠️ Mâu thuẫn` + lint |
| **Cập nhật NGƯỢC note cũ khi có info mới** | ✓ | ✓ | ✓ | ❌ **thiếu** (ta hầu như chỉ ADD) |
| **Quyết định ADD/UPDATE/DELETE/NOOP** | – | ✓ | – | ⚠️ chỉ ADD + ledger NOOP |
| Search 10k+ doc ~10ms | – | vector | ✓ FTS5 | ⚠️ BM25 in-memory (đủ quy mô vừa) |
| Skill/Instinct từ kinh nghiệm | – | – | ✓ | ❌ thiếu |
| Tự trị nền (nightly/cloud) | – | – | ✓ | ⚠️ có `dream` thủ công, chưa lịch |
| Coverage / provenance | – | ✓ | ✓ | ✅ coverage indicator + `sources:` |

**Kết luận:** Ta đã ngang SOTA ở *compile + discovery + contradiction*. Khoảng cách lớn nhất là
**memory evolution** (cập nhật ngược) và **quyết định cập nhật** — đúng phần A-MEM/Mem0 nhấn mạnh.

---

## 2. Bốn Phase (ưu tiên theo giá trị/đầu tư)

### Phase A — Memory Evolution (★ trọng tâm) — ✅ ĐÃ LÀM (2026-06-21)
> Biến ingest từ "chỉ thêm trang" → "tiến hoá bộ nhớ" như A-MEM + Mem0.
>
> **Shipped:** `resolve_action` (ADD/UPDATE/NOOP), `merge_page` (UPDATE an toàn, không ghi đè),
> `evolve_neighbors` (A-MEM tự nối 2 chiều). **+ Xử lý xung đột (2026-06-21):**
> `merge_page(contradicts=)` chèn callout ⚠️ Mâu thuẫn (lint bắt → người duyệt); `supersede_claim`
> (thông tin mới ĐÈ cũ AN TOÀN — claim cũ vào `## Đã thay thế (lịch sử)`, không xoá);
> `pages_referencing` (propagation: rà trang trỏ tới trang vừa đổi = cập nhật bộ nhớ lan toả).
> MCP: `wiki_save`(decision+auto_linked), `wiki_update`(contradicts+review_neighbors), `wiki_supersede`.
>
> **+ Auto-linker thông minh (2026-06-22):** `resolve_link_target` — khớp **viết tắt** (AI ↔
> Artificial Intelligence qua acronym), **ký hiệu** (`&` ↔ `and`), **alias** (`aliases:` trong
> frontmatter kiểu Obsidian) + fuzzy difflib. `resolve_action` dùng nó → không tách đôi 1 khái niệm
> thành trang trùng; `lint`/`check_links` alias-aware (link `[[AI]]` tới trang có alias không bị
> báo broken, vẫn tính inbound). `write_page`/`save_page`/MCP `wiki_save` nhận `aliases`.
> **Còn lại:** wiring vào `wiki.ingest` lập trình + UPDATE thông minh (LLM tích hợp tự động).

**A1. Quyết định per-concept ADD/UPDATE/NOOP (Mem0).**
Trong `wiki.ingest`, với mỗi trang ứng viên LLM định phân rã: đối chiếu `page_digest` + cosine với trang đã có.
- Khớp cao (đã có trang concept đó) → **UPDATE**: tích hợp claim mới vào trang cũ, gắn cờ nếu mâu thuẫn, tăng `source_count`, append `sources:`.
- Không khớp → **ADD** (như hiện tại).
- Trùng nội dung, 0 thông tin mới → **NOOP** (ledger đã làm phần này ở mức *file*; đây ở mức *concept*).

**A2. Cập nhật ngược láng giềng (A-MEM "link-then-evolve").**
Tái dùng `weak_ties()` đã có: sau khi ADD/UPDATE trang X, lấy top-k trang giống nhất chưa nối →
thêm `[[link]]` 2 chiều + (tuỳ chọn) để LLM bổ sung 1 dòng "## Liên quan" vào trang láng giềng.
→ graph **tự dày lên** mỗi lần ingest, không cần con người.

**Chạm code:** `wiki.py` (ingest decision, hàm `evolve_neighbors`), prompt mới; MCP `wiki_ingest`
trả thêm `decision` per page. **Test:** ADD→UPDATE→NOOP; ingest lần 2 cùng concept không tạo trùng.
**Rủi ro:** UPDATE sai làm hỏng trang tốt → bắt buộc qua WiCER `--verify` cho nhánh UPDATE (Phase D).

### Phase B — Scale Retrieval: SQLite FTS5 (Hermes), opt-in
> Hermes đạt ~10ms/10k doc bằng **SQLite FTS5** — stdlib, KHÔNG dep nặng, đúng ethos "0 vector DB".

- Thêm backend search `fts5`: index dẫn xuất (gitignored, rebuild được) từ markdown — markdown vẫn là nguồn chân lý.
- `search()` chọn backend: BM25 in-memory (mặc định, quy mô vừa) ↔ FTS5 (khi vault lớn). Hybrid với cosine giữ nguyên.
- **Chạm code:** `search_fts.py` (sqlite3 stdlib), `config.py` cờ `SB_SEARCH_BACKEND`. **Test:** index→query khớp BM25.
- Chỉ làm khi vault > ~1–2k trang. Hiện ~24 trang → **để sau**, nhưng chốt thiết kế.

### Phase C — Autonomy: Nightly self-loop (Hermes + Nightly Dreaming) — ◐ C1 ĐÃ LÀM
> Đã có `wiki dream`. Bước tiếp: cho nó **tự chạy + tự sinh Insight**.

**C1. ✅ Lịch nền $0 (kế thừa "Cloud Automation" v3.0).** `.github/workflows/nightly.yml`: cron
19:00 UTC (02:00 VN) chạy `wiki dream --out docs/nightly/<date>.md` + `wiki lint` + `wiki index`
→ commit báo cáo (cache model embedding). 0 LLM. Kích hoạt khi repo được push lên GitHub.
**C2. ⏳ Insight + Playbook (Hermes "skill from experience").** Sinh Insight (LLM) là việc của
agent: đọc weak-tie từ `wiki_dream` → `wiki_save` trang `Insight — X ↔ Y`. Playbook note cho
quy trình lặp lại — chưa làm. **Guardrail:** insight luôn `status=draft` → lint bắt "unreviewed_writeback".

### Phase D — Trust & Hygiene (chống ảo giác tích luỹ) — ✅ ĐÃ LÀM (2026-06-21)
> SOTA thật sự = *đáng tin*, không chỉ nhiều trang. Đây là phần phân biệt ta với "ingest bừa".

- **D1. ✅ Dọn trang suy diễn:** đã gắn cờ `> [!warning] Chưa kiểm chứng` + `status: unverified`
  (KHÔNG xoá — giữ provenance honesty) cho **9 trang**: 3 trang Hermes (nguồn URL bịa) + 6 trang
  cụm "tiền bạc" (`source_count 0`, ngoài phạm vi PKM). ECC giữ lại (có capture thật).
- **D2. ✅ Source audit lint:** `lint()` thêm category `untraceable_sources` — URL nguồn không có
  bản capture trong `00_Inbox` (provenance không truy được). MCP `wiki_lint` trả thêm field này.
- **D3. ~ Theo thiết kế:** `merge_page` (UPDATE) **append, không ghi đè** → fact cũ không mất.
  WiCER `--verify` áp dụng khi wiring UPDATE thông minh (LLM) vào ingest lập trình (Phase A "còn lại").
- **D4. ✅ Coverage gate:** `query_context`/`answer` gắn `coverage`+`status`; prompt dặn trang
  `unsourced`/`⚠️CHƯA KIỂM CHỨNG` CHỈ tham khảo, không làm căn cứ chắc chắn.

---

## 3. Thứ tự thực thi đề xuất

```
D1 (dọn ảo giác — nhanh, an toàn)
  → A1 (ADD/UPDATE/NOOP)  → A2 (evolve neighbors)   ← trọng tâm SOTA
    → D2/D3 (audit + verify bảo vệ nhánh UPDATE)
      → C1/C2 (nightly tự trị)
        → B (FTS5, chỉ khi vault lớn)
```

## 4. Scope guard (KHÔNG làm)
- ❌ Vector DB / Neo4j / GraphRAG — đã gỡ ở pivot, FTS5 + cosine đủ.
- ❌ Tính năng "in tiền"/monetization trong vault — ngoài mục tiêu PKM, nhiều phần ảo giác.
- ❌ Tự cài Hermes Agent vào dự án — ta *học pattern* (skill-from-experience, FTS5, self-loop), không phụ thuộc binary của họ.
- ❌ UI 3 cột / desktop app — Obsidian + graph view native đã đủ; không dựng app riêng.
- ❌ Sửa/xoá nguồn raw hay trang user mà chưa hỏi (guardrail CLAUDE.md §6).

## 5. Định nghĩa "Done" cho v4.0
- `wiki ingest` cùng 1 concept 2 lần → **không** tạo trang trùng, trang cũ giàu thêm (UPDATE) + `source_count` tăng.
- Sau ingest, ≥1 link 2 chiều mới tự xuất hiện giữa trang mới và láng giềng (A2).
- `wiki lint` 0 broken, 0 "nguồn không truy được"; mọi trang `type=note` nền đều `status=draft` chờ duyệt.
- Toàn bộ test xanh + ruff sạch; mỗi module mới có test.
```
