# CLAUDE.md — Second Brain (LLM-Wiki)

> Hướng dẫn cho AI agent. Quy ước: diễn giải tiếng Việt, thuật ngữ + định danh code giữ tiếng Anh.
> **Bối cảnh CHUNG cho mọi agent (bản đồ code, quy ước, bẫy môi trường, việc còn mở): [`AGENTS.md`](AGENTS.md).**
> **Hợp đồng bảo trì wiki chi tiết: [`vault/_Wiki/_meta/_SCHEMA.md`](vault/_Wiki/_meta/_SCHEMA.md) — đọc trước khi đụng `_Wiki/`.**
> **Giải thích từng luồng/phương pháp đến bản chất + "hơn SOTA ở đâu": [`docs/KIEN-TRUC-PHUONG-PHAP.md`](docs/KIEN-TRUC-PHUONG-PHAP.md).**
> **Mô tả CHI TIẾT từng module + mọi lệnh `sb` kèm số đo: [`docs/BAN-DO-CODE-VA-LENH.md`](docs/BAN-DO-CODE-VA-LENH.md) — file này chỉ giữ quy tắc + bản đồ ngắn (nạp mỗi phiên).**

## 1. Dự án là gì

"Bộ não thứ hai" theo pattern **LLM-Wiki** (Karpathy): thay vì RAG tra-cứu-lại mỗi query,
LLM **biên dịch kiến thức MỘT LẦN** vào wiki markdown liên kết chéo (`vault/_Wiki/`) rồi giữ
luôn cập nhật. Người dùng: tìm nguồn, hỏi câu đúng. LLM: tóm tắt, liên kết chéo, ghi sổ.

> Lịch sử: dự án từng có tầng GraphRAG/Neo4j/embedding-RAG (Phase 0–20), **đã gỡ ở pivot
> 2026-06-20**. Xem `git log` nếu cần bối cảnh cũ.

**Ba lớp:**
| Lớp | Vị trí | Ai sửa |
|---|---|---|
| **Raw sources** (bất biến) | `00_Inbox/` — thả MỌI nguồn vào 1 chỗ | người curate; **LLM chỉ đọc** |
| **Wiki** (tích lũy) | `_Wiki/` — trang concept/entity + `index.md` + `log.md` | **LLM sở hữu hoàn toàn** |
| **Schema** | `_Wiki/_meta/_SCHEMA.md` + file này | người + LLM co-evolve |

## 2. Cấu trúc code (chi tiết + số đo: [`docs/BAN-DO-CODE-VA-LENH.md`](docs/BAN-DO-CODE-VA-LENH.md))

`tools/secondbrain/` — import là `secondbrain`. Stack: Python 3.11 + uv · Typer/Rich · python-frontmatter · litellm (ingest) · onnxruntime/fastembed (search) · pytest/ruff. **0 Neo4j, 0 vector DB.**

| Module | Vai trò |
|---|---|
| `config.py` `llm.py` `embeddings.py` `vault_io.py` | Settings `SB_*` · `llm.complete(task=compile\|cheap\|privacy)` · embed EmbeddingGemma-300M ONNX (cache `.fastembed_cache/`) · đọc/ghi note |
| `wiki/` ★ (14 module) | Lõi: `retrieval` search/`query_context` · `memory` save/update/merge/evolve · `ingestion` ingest + WiCER · `pages` ghi trang + sanitize link · `maintenance` lint/gate/dream · `answering` · `multihop` · `ledger` provenance · `persona` · `templates` mẫu báo cáo |
| `repair.py` `concepts.py` | Vault tự sạch 0-LLM (nightly `--apply`) · trang khái niệm tự xây + MOC |
| `capture.py` `office.py` | Web/file/text → `00_Inbox` (paper = toàn văn HTML/PDF/bản mở, `capture upgrade` nâng note chỉ-tóm-tắt; chống trùng theo nguồn) · .docx/.xlsx/.pptx/.pdf |
| `radar/` | Crawl RSS → chủ đề 2 lớp (tóm tắt ↔ chi tiết) → dedupe/merge/relink/autolink |
| `wikilink.py` `linking.py` | Auto-wikilink cascade T0 Aho-Corasick → T1 cổng ngữ nghĩa · gợi ý note liên quan |
| `eval.py` `ragas_eval.py` `errorbook.py` `facts.py` | Recall@k đường production · RAGAS native · golden từ NGUỒN THÔ · sổ lỗi 7 loại → luật vào prompt + luật HỌC được (designer kiểu MemSkill, `--evolve`) · trích fact + biên dịch ĐỆ QUY nguồn ≥40 fact (RLM) |
| `conjecture.py` `relations.py` `focus.py` `deep.py` | Giả thuyết ý tưởng (ghép chưa nối / dịch kết quả A→B / ghép theo loại lỗi qua lớp quan hệ có kiểu, chọn bộ nên thử kiểu ACORN) · tiêu điểm radar theo mục tiêu · đọc sâu note thô kiểu RLM-lite (code lọc → model đọc lô có trần → code gộp/đếm) |
| `cli.py` `mcp_server.py` | CLI `sb` (54 lệnh) · MCP 23 tool |

## 3. Lệnh (giải thích + số đo từng lệnh: [`docs/BAN-DO-CODE-VA-LENH.md`](docs/BAN-DO-CODE-VA-LENH.md))

```bash
uv sync --all-extras && uv run pytest && uv run ruff check .   # (--all-extras: chỉ --extra ai sẽ GỠ pytest/ruff/pypdf) PHẢI xanh trước khi báo "xong"
cp .env.example .env                 # cấu hình AI/key 1 lần (MCP: docs/mcp-setup.md)
uv run sb capture url|file <...>                             # → 00_Inbox (raw, bất biến)
uv run sb capture upgrade [--apply]                          # note chỉ-tóm-tắt → toàn văn tại chỗ (bản cũ → .trash)
uv run sb wiki ingest <note> [--verify]                      # raw → trang wiki (cần LLM)
uv run sb wiki query|ask "<câu hỏi>"                         # truy hồi (ask theo mẫu báo cáo; --multihop cho câu đa-hop)
uv run sb wiki lint · gate · repair [--apply] · fix-links    # sức khoẻ vault (0 LLM, repair/fix-links DRY-RUN)
uv run sb wiki dedupe → merge "<GIỮ>" "<GỘP>" [--apply]      # gộp trang trùng (DRY-RUN mặc định)
uv run sb wiki rename "<CŨ>" "<MỚI>" [--apply]                # đổi tên sai nghĩa + redirect link
uv run sb wiki index · persona · dream · link · alias-index · consolidate · archive · measure · errorbook
uv run sb eval qa · raw · bench · multihop · ragas · longctx · golden  # đo truy hồi (raw = hỏi bằng chữ NGUỒN, chống thiên vị self-test; longctx = wiki vs đọc thẳng nguồn thô)
uv run sb radar crawl --days 7 --enrich → notes → rekind → focus   # nightly: .github/workflows/nightly.yml
uv run sb radar today [--hours 168] [--top 20] · sources        # bản tin XẾP THEO ĐIỂM (mọi nguồn, 0 LLM) · xem bot tự chỉnh nguồn (radar/score.py, radar/sources.py)
uv run sb radar terms · dedupe · merge · autolink · concepts   # phân tích + dọn radar (DRY-RUN mặc định)
uv run sb radar reground [--apply]                           # trang khái niệm tự sinh 0 nguồn → gắn bài Wikipedia + viết lại từ bài
uv run sb radar conjecture [--focus X] [--mode transfer] [--apply]   # giả thuyết: vấn đề × năng lực CHƯA nối, hoặc DỊCH kết quả A→B → thẻ + điểm + Elo (DRY-RUN 0 LLM)
uv run sb radar conjecture --plan [--weeks 4] · --mark <trang> --status xác-nhận|bác-bỏ   # bộ ý NÊN THỬ kiểu ACORN, tự hiệu chỉnh theo kết quả
uv run sb radar conjecture --mode typed · --save thẻ.json   # ghép theo LOẠI LỖI chung (lớp quan hệ) · nạp thẻ viết sẵn
uv run sb radar relations [--sample 30] [--out f.json]   # lớp quan hệ có kiểu (0 LLM): loại lỗi, chỉ số, benchmark; kiểm số với note thô
uv run sb wiki deep "<câu hỏi gom/đếm>" [--terms a,b] [--since 90d] [--no-llm]   # đọc sâu nhiều note thô kiểu RLM-lite, kèm độ phủ
uv run sb radar focus [--days 1] [--write] [--backtest] [--mark <note> --useful|--not-useful]  # tiêu điểm theo mục tiêu (kiểu ACORN, 0 LLM)
$env:SB_VAULT_PATH="radar-vault"; uv run sb …                # mọi lệnh chạy được trên vault radar
```

MCP tools: `read_brain` `reflect_to_brain` `save_learning` `list_notes` `wiki_ingest` `wiki_query` `wiki_ask` `wiki_read` `wiki_grep` `wiki_save` `wiki_update` `wiki_supersede` `wiki_lint` `wiki_dream` `wiki_deep` `conjecture_brief` `conjecture_save` `conjecture_plan` `radar_focus` `radar_focus_feedback` `capture_from_url` `capture_file` `capture_text`.

> **Chủ động dùng MCP:** mô tả tool tự nhận diện vault (tech-radar = tin công nghệ/AI mới; secondbrain = kiến thức cá nhân). `wiki_ask(question, mode)` / `read_brain` / `wiki_query` trả `report_template` khi câu hỏi dạng báo cáo → ĐIỀN theo mẫu (giữ bảng, trích `[[nguồn]]`). `wiki_read` = đọc full trang + link RA để đi tiếp (multi-hop).
> **NGÂN SÁCH ngữ cảnh khi truy hồi (2026-09-20):** đường đọc-thân tiêu 12.000 ký tự từ trang hạng cao xuống — trang đầu nguyên văn, trang kế bị cắt theo MỤC khớp query nhất (ghi rõ `✂️ Mục chưa hiện`), trang còn lại chỉ có THẺ (`outline` + `links` + `body_omitted`). **Thiếu thì gọi `wiki_read([tên trang])`** (không giới hạn, đọc được cả nguồn thô) — ĐỪNG đoán. Thẻ có `same_source` (`↔ Cùng nguồn thô: …`) = trang ANH EM biên dịch từ cùng note thô — 1 paper hay bị chẻ làm nhiều trang, ĐỌC TIẾP mấy trang đó trước khi kết luận nguồn chỉ nói ngần ấy. Thẻ có `near_duplicate_of` = trang GẦN TRÙNG một trang đã có thân (cos ≥ 0.90, xMemory — NeurIPS 2026) nên chỉ trả thẻ để ngân sách dành cho trang bổ trợ; thường không cần đọc thêm. Đo golden 40 câu: 15.406 → 6.543 token/câu (−58%), đáp án vẫn đủ 40/40 vì 39/40 câu đáp án nằm ngay trang hạng 1.
> **ĐỘ PHỦ NGUỒN (2026-09-23):** `wiki_save` với `sources=[note thô]` trả `source_coverage` (0 LLM): số trang đang trích nguồn vs `suggested_min_pages`, **số chốt** (số liệu trong ABSTRACT), công thức, `missing_facts` (dòng định lượng chưa có trên trang). `thin=true` (thiếu số chốt/công thức) HOẶC `under_split=true` (nguồn ≥2.000 từ mà mới 1–2 trang — kiểu 'nông mà không rỗng') ⇒ `next_step` bắt đọc tiếp nguồn rồi bổ sung/TÁCH trang — hoặc `sb wiki enrich <trang>` (0 LLM, dán khối định lượng còn thiếu từ raw). Lý do: Gemini từng gói paper 65 KB/31 mục vào 1 trang 4 KB, giữ 4/99 số và 0/63 công thức mà server vẫn báo OK.
> **GIẢ THUYẾT Ý TƯỞNG (2026-12-18):** `conjecture_brief` (0 LLM) ghép VẤN ĐỀ (trang ⚠️ + `_meta/problem-seeds.md`) × NĂNG LỰC mà vault CHƯA nối (kiểu Swanson A–B–C; bỏ cặp đã link / cùng nguồn thô; mỗi vấn đề ≤1, mỗi năng lực ≤2) → agent viết THẺ (giả thuyết, cơ chế, bài thử nhỏ nhất, bỏ nếu, checklist khả thi) → `conjecture_save` chấm điểm (khả thi = checklist, bằng chứng/độ nóng = code đếm từ vault; novelty bị kéo theo breadth vì LLM-judge thưởng ý hẹp) + đấu cặp Swiss/Elo (đảo thứ tự A/B, lệch → hoà). Ghi `Giả thuyết — …` + `Bảng giả thuyết`; `conjecture_status` do NGƯỜI đổi, lưu lại không ghi đè. Cơ sở: Si et al. ICLR 2025, AI co-scientist, Ideation Arena, Ideation–Execution Gap, Limits of LLM-as-Judge. **Dịch kết quả** (`mode=transfer`): câu KẾT QUẢ đã có ở lĩnh vực A × câu VẤN ĐỀ cùng lỗi ở B, điểm = giống mức câu − giống mức trang (loại suy xa); thẻ bắt buộc `mapping` A↔B + `breaks_if`. **Chọn bộ nên thử** (`conjecture_plan`, kiểu ACORN): P(qua bài thử) = logistic MAP từ điểm sàng lọc (prior 30%, tự hiệu chỉnh từ ý xác-nhận/bác-bỏ) × giá trị (0,25 + 0,75·tác động) → bộ tối ưu trong ngân sách tuần (vét cạn ≤16 ý), ý cùng vấn đề giảm dần, + 1 suất ngẫu nhiên; mục 'Nên thử tiếp' trên Bảng giả thuyết.
> **TIÊU ĐIỂM THEO MỤC TIÊU (2026-12-18, kiểu ACORN):** `radar_focus` chấm MỌI tin thô theo độ gần (embedding, z theo mục tiêu trên kho 14 ngày) với mục tiêu NGƯỜI viết (giả thuyết trên Bảng giả thuyết theo trạng thái, `_meta/problem-seeds.md`, `_meta/focus-targets.md`) → q = P(tin đổi quyết định) qua 2 Normal + log Bayes factor, hiệu chỉnh CHỈ bằng nhãn người (tin tự capture + `radar_focus_feedback`; nhãn LLM không hiệu chỉnh) → chọn tham lam Σ_t w_t[1−Π(1−q)] (lợi ích giảm dần trong cùng mục tiêu, dừng khi lợi ích biên < 0,15) + 1 tin ngẫu nhiên ngoài mục tiêu. Backtest 13 tin tự capture (EmbeddingGemma): focus 7/13 trúng top-5, max-score 6/13, ngẫu nhiên 0,3; phủ 4,5 vs 3,5 mục tiêu — mẫu nhỏ, có rò rỉ ở 3 điểm ontology. Nội dung tin giữ khách quan; mục tiêu chỉ quyết định THỨ TỰ đọc.
> **Memory Evolution (A-MEM/Mem0):** `wiki_save` trả `decision` (add/update/noop) + `auto_linked` (nối 2 chiều: cosine ≥0.62 VÀ gần nhau hai chiều). Khái niệm đã có trang → `wiki_update` (BỔ SUNG, `contradicts=` gắn cờ ⚠️) thay vì tạo trùng; claim cũ SAI → `wiki_supersede`. Cả hai trả `review_neighbors` → rà trang trỏ tới.

## 4. Workflow (chi tiết ở `_Wiki/_meta/_SCHEMA.md`)

- **Ingest**: đọc nguồn raw (KHÔNG sửa) → tổng hợp vào trang concept (TÍCH HỢP, không chép) → gắn cờ `> ⚠️ Mâu thuẫn:` nếu trái claim cũ → cập nhật `index.md` → append `log.md` (`## [date] ingest | <nguồn>`).
- **Query**: đọc `index.md` trước → drill trang liên quan → trả lời **kèm trích nguồn** `[[...]]` → câu trả lời giá trị thì lưu thành trang wiki mới (đừng để trôi vào chat).
- **Lint**: định kỳ `sb wiki lint` — orphan, broken link, stale, thiếu cross-reference. Đề xuất câu hỏi/nguồn mới.

## 5. Quy ước

- Trang wiki: frontmatter `type/tags/sources/updated/status/source_count` (xem `_SCHEMA.md`). Tên trang ngôn ngữ tự nhiên, **không trùng** slug note raw.
- **WIKI CHỈ LINK WIKI (2026-09-20).** `[[Tên Trang]]` chỉ dùng cho trang trong `_Wiki/`. Trích nguồn thô trong THÂN = link URL GỐC `[Nhãn](https://…)` (không có URL → chữ thường); `sources:` frontmatter = **slug trơn** (`2026-09-20_arxiv_…`), KHÔNG `[[…]]` — Obsidian coi wikilink trong properties là link thật nên đồ thị wiki lẫn nút `00_Inbox`, bấm khái niệm ra bản copy thay vì paper. `write_page` + `sb wiki repair` tự chuyển (`wiki.raw_cites_to_urls`); note radar (tag `type/radar`) được MIỄN — danh sách `## Nguồn` là provenance của bản tin, pipeline radar sở hữu.
- Tên trang = TÊN KHÁI NIỆM tự nhiên (`AWQ (Activation-aware Weight Quantization)`), KHÔNG phải nguyên tiêu đề paper viết HOA — `save_page` từ chối kiểu viết HOA, tiêu đề đầy đủ để trong thân + `aliases`.
- Code: mọi LLM qua `llm.complete()`; embedding qua `embeddings.embed()`; đọc note qua `vault_io`. Import dep nặng lười (trong hàm). Type hints + pass `ruff`. Pipeline idempotent.
- **Multi-AI routing:** mọi LLM qua `llm.complete(prompt, task=…)` → `compile` (nặng: ingest/answer/verify, `SB_LLM_COMPILE`) · `cheap` (batch radar, `SB_LLM_CHEAP`) · `privacy` (note nhạy cảm/offline, `SB_LLM_PRIVACY`) · `default`. Rỗng ⇒ `SB_LLM_MODEL`, mọi task qua `SB_LLM_FALLBACK`. MCP là mặt phẳng đa-client (Claude Code · Antigravity · Cursor) trên cùng 1 vault.
- **Thang LƯỜI (ponytail): dừng ở bậc đầu tiên đúng, TRƯỚC khi viết code.**
  ① Có cần tồn tại không (YAGNI)? ② Repo đã có helper/pattern → tái dùng. ③ stdlib làm được?
  ④ Dep đã cài làm được? ⑤ Một dòng được không? ⑥ Chỉ khi đó: ít code nhất mà chạy. Fix bug = sửa HÀM DÙNG
  CHUNG một lần (root cause), không vá từng call-site. Xoá hơn thêm; diff ngắn nhất thắng — nhưng chỉ sau khi
  HIỂU luồng thật. KHÔNG lười ở: hiểu vấn đề, validate biên, test (mỗi logic mới ≥1 kiểm chứng chạy được),
  bảo mật. Đơn giản hoá có trần đã biết → chú thích `ponytail:` nêu trần + đường nâng cấp.
- Commit: tiền tố `feat/fix/docs/refactor/chore:`, mô tả "tại sao".

## 6. Guardrails

- ⛔ KHÔNG commit `.env` / API key.
- ⛔ **LLM chỉ ghi vào `_Wiki/`.** KHÔNG sửa/xoá note raw (`00_Inbox`…) khi chưa hỏi — đó là dữ liệu thật của user.
- ⚠️ Note nhạy cảm không gửi lên cloud LLM. Nghi ngờ thì hỏi.
- ✅ Test trước khi báo "done" (`pytest && ruff check`); thêm test cho mỗi module mới.

## 7. Hành vi với "bộ não" (BẮT BUỘC)

0. **DÙNG MCP TOOL, ĐỪNG `ls`/`cat`/`grep` vault thủ công.** Khi cần đọc kiến thức trong vault: gọi `read_brain` / `wiki_query` (server `secondbrain`) hoặc server `tech-radar` cho radar-vault — TRƯỚC TIÊN, chủ động, không đợi user nhắc. Chỉ đọc file thô bằng shell khi tool báo không có hoặc cần sửa file. Lý do: tool đã lo hybrid search (BM25+cosine, lọc stopword Việt) + tiêm persona → chính xác hơn `cat` nhiều. Tìm CHÍNH XÁC (tên riêng, con số, công thức, cụm nguyên văn) → `wiki_grep` (Direct Corpus Interaction, NeurIPS 2026 — grep thắng tìm theo nghĩa ở loại câu này), không grep file thủ công. Thân dài (`wiki_read`/ingest) trả theo LÁT: có `next_offset` → đọc tiếp tới hết.
1. **Tra wiki TRƯỚC khi search web.** User hỏi kiến thức → gọi `wiki_query` / `read_brain` trước. Có thì trả lời dựa trên wiki, nói rõ `(Từ wiki: <tên trang>)`. Chỉ search web khi wiki thiếu/cũ.
2. **Hỏi lưu kiến thức mới.** Sau khi giải thích concept có giá trị tham khảo lại → hỏi *"Lưu vào vault không?"* → nếu đồng ý gọi `save_learning` (tự gắn `[[wikilink]]`). Cân nhắc `wiki_ingest` để tổng hợp vào trang concept. KHÔNG hỏi lưu với thao tác file / chit-chat.
3. **Thêm NGUỒN = capture + ingest TRONG 1 LƯỢT.** "Thêm/add/lưu paper/bài/URL/file vào vault/wiki/não" → `capture_from_url`/`capture_file`/**`capture_text` (nội dung người dùng DÁN vào chat)** (mặc định `ingest=true`, trả luôn hướng dẫn ingest) → viết trang NGAY, KHÔNG dừng ở `00_Inbox`, KHÔNG hỏi lại (`ingest=false` chỉ khi người dùng nói "chỉ lưu/đọc sau"). arXiv/trang publisher tự lấy TOÀN VĂN (HTML → PDF → bản mở qua DOI/tiêu đề); vẫn `fulltext: false` (trả phí) → làm theo `verify_required`: web search bản MỞ rồi capture lại, không có thì kiểm chứng từng claim bằng nguồn độc lập trước khi ghi wiki. Trang viết từ nguồn qua `wiki_save`: `type` concept|entity + `summary` + `sources=[note thô]` + aliases; CHỈ điều nguồn nói, trích `[[slug|nhãn]]` inline, giữ nguyên số/công thức/bảng, paper đủ vấn đề→phương pháp→thí nghiệm→hạn chế, `## Liên quan` chỉ trang thật sự liên quan (chi tiết AGENTS.md §4).
4. **TÁCH, KHÔNG TRÙNG, KHÔNG XOÁ NGẦM (2026-10-03).** Tài liệu dài → nhiều trang khái niệm, **mỗi ý ở ĐÚNG MỘT trang**, trang tổng quan chỉ giữ ý chung + bảng link. `wiki_save` TỪ CHỐI khi: thân > 25.000 ký tự (`oversized`), ≥3 câu ≥8 từ đã có NGUYÊN VĂN ở trang khác (`duplicate` — chỉ tính câu MỚI, trang cũ vẫn sửa được), alias trùng TÊN trang đã có (`alias_clash`), ≥5 SỐ ĐO mới mà không có nguồn thô (`unsourced_numbers` — kết quả thí nghiệm của dự án thì để trong callout `> [!note] Kết quả nội bộ …`, hoặc `capture_text` log rồi trích), tên trang = NGUYÊN tiêu đề paper (`paper_title`), trang THỨ HAI cho cùng paper (`same_paper` — `wiki_update` trang có sẵn; trang khái niệm con của paper vẫn được), trang VỎ <10 từ văn xuôi dù có nguồn (`stub`), trang thứ hai cùng TÊN LÕI + chung nguồn (`same_concept` — vd `X` và `X (MRL)`). **KHÔNG BAO GIỜ xoá/đổi tên file `_Wiki/` bằng filesystem** — link gãy âm thầm; dùng `sb wiki merge|rename|archive` (có log). Lint bắt: `duplicated_passages`, `oversized_pages`, `vanished_pages`, `unsourced_numbers`, `same_concept_pages`, `stub_pages` (<40 từ); `sb wiki repair --apply` (nightly) tự gỡ khối trùng KHÔNG MẤT CHỮ (giữ ở trang sát chủ đề nhất). Lý do: Gemini dồn bản đặc tả ERCF 36k ký tự vào 1 trang (`sources: []`) rồi xoá 4 trang đã tách bằng filesystem.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **tech-radar-brain** (48689 symbols, 53095 relationships, 477 execution flows).

> Index stale? Run `node .gitnexus/run.cjs analyze --index-only` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? Bootstrap with `npx`, `bunx`, or `pnpm dlx` — e.g. `bunx gitnexus@latest analyze` (npm 11 npx crash; #1939).

## Always Do

- **MUST run impact before editing.** Use `impact({target: "symbolName", direction: "upstream"})` or `node .gitnexus/run.cjs impact "symbolName" --direction upstream --repo .`; report callers, processes, and risk. Never substitute grep for graph analysis.
- **MUST analyze graph changes before committing.** Use `detect_changes({scope: "all"})` (MCP) or `node .gitnexus/run.cjs detect-changes --scope all --repo .` (CLI fallback). `partial: true` or `truncated: true` is not a clean check — a zero means unseen, not unaffected; re-run it. For regression review: `detect_changes({scope: "compare", base_ref: "main"})` or `node .gitnexus/run.cjs detect-changes --scope compare --base-ref "main" --repo .`.
- MUST warn on HIGH/CRITICAL `risk` pre-edit; never use `riskSharedAxes` to waive a HIGH/CRITICAL `risk` warning. Compare File/symbol: MCP File omits axes; Graph-RAG expands File.
- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero.
- **MUST use `query({search_query: "concept"})` for concepts/flows, `context({name: "symbolName"})` for a named symbol, or `impact` for blast radius, on read-only callers, dependencies, imports, or execution flow.** Graph first; text search only for empty/`UNKNOWN`/literals.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method before MCP/CLI impact analysis.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis, and never read `UNKNOWN` as an all-clear — it means the walk could not answer, which is the one verdict that requires confirming by other means.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit before MCP/CLI graph change analysis.

## Resources

| Resource | Use for |
| --- | --- |
| `gitnexus://repo/tech-radar-brain/context` | Codebase overview, check index freshness |
| `gitnexus://repo/tech-radar-brain/clusters` | All functional areas |
| `gitnexus://repo/tech-radar-brain/processes` | All execution flows |
| `gitnexus://repo/tech-radar-brain/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
| --- | --- |
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->
