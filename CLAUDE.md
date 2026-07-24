# CLAUDE.md — Second Brain (LLM-Wiki)

> Hướng dẫn cho AI agent. Quy ước: diễn giải tiếng Việt, thuật ngữ + định danh code giữ tiếng Anh.
> **Hợp đồng bảo trì wiki chi tiết: [`vault/_Wiki/_meta/_SCHEMA.md`](vault/_Wiki/_meta/_SCHEMA.md) — đọc trước khi đụng `_Wiki/`.**
> **Giải thích từng luồng/phương pháp đến bản chất + "hơn SOTA ở đâu": [`docs/KIEN-TRUC-PHUONG-PHAP.md`](docs/KIEN-TRUC-PHUONG-PHAP.md).**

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

## 2. Cấu trúc code

```
tools/secondbrain/   # import là `secondbrain`
  config.py vault_io.py llm.py embeddings.py   # nền tảng (đọc/ghi note, LLM, embed — cache model GHIM .fastembed_cache/ repo, KHÔNG %TEMP% kẻo Windows dọn mất → ngữ nghĩa degrade âm thầm; MẶC ĐỊNH 2026-07-21 = EmbeddingGemma-300M int8 (onnx-community/embeddinggemma-300m-ONNX), chạy THẲNG onnxruntime KHÔNG qua fastembed — vì fastembed lấy output[0]=last_hidden_state, ta cần `sentence_embedding` đã bake mean-pool→2 Dense Matryoshka→normalize; tokenize bằng `tokenizers` (BOS sẵn trong tokenizer.json, khớp transformers), KHÔNG prompt (đo độ nhạy: 'none' đối xứng ngang/hơn asym query|doc → query≡doc, 0 đổi call-site). A/B THẬT (docs/eval/bench-embeddinggemma.md): dense EN 74.5→91.0, JA 51.5→75.5 hit@1, hybrid cũng nhích (khác Qwen3 vốn hoà) — VƯỢT cả mpnet lẫn Qwen3; giá chỉ chậm embed tài liệu ~20% (2.6 vs 3.2 đoạn/s, 1-lần có cache; query-time không đổi), Matryoshka-256 cắt vector 3× gần như không mất chất. Opt-in đổi qua SB_EMBEDDING_MODEL: mpnet đa ngữ (…mpnet-base-v2, nhanh hơn ~20% chất kém hơn) · Qwen3-0.6B (electroglyph/Qwen3-Embedding-0.6B-onnx-uint8, đa-hop EN mạnh nhưng CPU 3.5× chậm — bench-qwen3.md). Cache-key embed_cached gồm tên model → đổi model tự re-embed, không lẫn vector khác chiều)
  linking.py          # auto-link cosine (0 LLM) — gợi ý note liên quan (`sb link`)
  wikilink.py         # Cascade auto-wikilink PRECISION-FIRST: T0 Aho-Corasick từ-điển alias (đa ngữ VN/JP/EN, mask code/frontmatter/link giữ-offset, boundary \p{L} — Latin cạnh CJK/kana VẪN nối 'GPTは' nhưng 'GPTX' không, full-width ＧＰＴ↔GPT gập 1:1 giữ offset, CJK longest-match, first-occurrence) → 1 candidate auto-link; ≥2 → T1 margin-rule (cosine ngữ cảnh vs profile) → link/gray; gray → link-review.md (chờ duyệt); gate=cổng ngữ nghĩa BẮT BUỘC mọi link (vault alias đa nghĩa như radar), review=False cho vault bot. Dry-run diff; T2 (LLM/GLiNER) chưa hiện thực — hướng mở rộng
  eval.py             # Eval harness (H2/H3): naive_rag baseline (A1: chunk raw + embed theo lô) vs compiled-wiki (A2: hybrid + sources) → recall@k trên golden set (0 LLM); compare_full (cost/scale/nhiễu); compare_multihop (A/B bandit vs FIFO); bench_public (HotpotQA+XQuAD-vi, ablation 5 arm fusion, lô embed nhỏ chống OOM); make_noise/generate_golden (opt-in LLM) → docs/eval/{report,multihop-report,bench-public}.md
  capture.py          # capture web/commit/rss/meeting/file → 00_Inbox (raw)
  radar.py            # Tech-Radar: crawl RSS tin SÁT NGÀY, lọc CHỈ AI/IT (_is_relevant, bỏ vật lý/khí hậu/chính trị) + dedup + lọc --days → AI GOM thành 2 LỚP/chủ đề: note TÓM TẮT (chắt lọc Điểm chính) ↔ note CHI TIẾT (KHO tích luỹ) — CHỈ thông tin, KHÔNG ý tưởng KD; chủ đề ỔN ĐỊNH ĐỊNH DANH (cosine khớp chủ đề tái xuất về note cũ → chống phình/trùng), CHI TIẾT khi cập nhật thì LLM TÍCH HỢP mới vào cũ (guard union zero-loss → không mất fact) thay vì ghi đè; truy nguồn [[raw]] + bảng nổi cộm DECAY + `dedupe` gộp trùng (Gemini); TỪ KHOÁ mỗi chủ đề → frontmatter aliases (merge giữ cũ) + cascade auto-wikilink TỪ-KHOÁ giữa trang kiểu Wikipedia (0 LLM, backfill alias 0-LLM từ tiêu đề với df-filter 2 mức chống từ-vựng-chung, gray bỏ không spam review)
  office.py           # trích text .docx/.xlsx/.pptx (stdlib zip+xml) + .pdf (pypdf, --extra pdf)
  errorbook.py        # Error Book (LLM-Wiki SOTA arXiv 2605.25480 — evolvability): sổ lỗi BỀN 7-loại (dangling/incomplete/malformed-ref/unseen-overwrite/index-inconsistency/unsupported-fact/contradiction) ở _meta/.error_book.jsonl; discover (0 LLM, tái dùng lint) → open_constraints (luật NL) NHÉT vào compile prompt ingest → LLM ngừng lặp lỗi → verify_close; Layer-1 autofix (rebuild index) + Layer-2 verify_facts_llm (opt-in)
  wiki.py        ★    # ingest (+constraint injection từ errorbook)/query/lint + index.md/log.md + search BM25+cosine; answer_multihop + wiki_read = COMPOSITIONAL retrieval (search→read→đi theo [[link]]→sufficiency→replan, SOTA)
  cli.py mcp_server.py
tests/  302 xanh (gồm test_embeddings: định tuyến EmbeddingGemma onnxruntime vs fastembed + batch/thứ-tự; test_privacy_judge: is_sensitive_note QUÉT NỘI DUNG secret (precision-first) + PII SỐ THẺ (Luhn+tiền-tố+hình-dạng, 0 oan) + _judge_answerable on_parse_fail (multihop không dừng sớm); eval A1-hybrid (baseline công bằng chunk raw + BM25 → tách lợi ích paradigm khỏi retrieval); test_integration_memory: vòng đời bộ nhớ E2E; wizard setup (.env/MCP merge không-đè/shortcut mở Obsidian); web ask định tuyến ĐA-BƯỚC (multihop) + forward RERANK toggle; search bật CE qua tham số rerank; auto-linker fuzzy/alias; autolink + cổng ngữ nghĩa; cascade wikilink T0/T1 (mask giữ-offset, boundary VN, CJK longest-match, idempotent, alias đa ngữ, gray); TIẾNG NHẬT mọi ca (CJK không-dấu-cách longest-match, Latin-cạnh-kana 'GPTは' vẫn nối, full-width ＧＰＴ↔GPT, katakana alias, mask code, BM25 bigram CJK, _has_cjk phủ half-width katakana); multi-AI routing theo task; Error Book tự-tiến-hoá (7-loại-lỗi discover/constraint-injection/verify-close + Layer-2 fact-check, SOTA); compositional multi-hop retrieval (đi theo [[link]]/sufficiency/patience/budget, browse-vs-search-first, BANDIT frontier relevance×diversity+UCB, SOTA); eval A1-vs-A2 recall + chunk + naive-retrieve + compare_full đa-góc-độ (recall@k×k, cost/RAM, scale_probe nở-tuyến-tính, nhiễu bản-trùng deterministic) + measure chi-phí-nhập-liệu; temporal hygiene (archive loại khỏi search + review_by); lint thiếu-aliases/summary; retrieval lọc stopword Việt + thưởng khớp-tiêu-đề + recency prior (mild, không lấn relevance); mẫu báo cáo auto-detect (news/deepdive/daily/compare/decision) + nhồi log.md cho daily; MCP tool tự-nhận-diện-vault + wiki_ask trả template + read_brain/wiki_query nhồi report_template cho câu hỏi báo cáo; persona tự sinh từ vault; radar crawl/dedup/lọc-ngày/lọc-AI-IT/2-lớp/decay/term-trends + khớp-chủ-đề-ổn-định + detail tích-hợp-zero-loss + dedupe trùng + MERGE gộp chủ đề (union zero-loss + redirect-invariant 0-link-treo) + TỪ-KHOÁ→aliases (cả 2 chính tả KHOÁ/KHÓA, merge giữ cũ) + backfill alias 0-LLM (brandish, df-filter 2 mức chống từ-chung) + wikilink từ-khoá qua CỔNG ngữ nghĩa gate (cosine ngữ-cảnh↔trang, không đạt/offline → KHÔNG link); fetch retry-backoff + feed song song) · scripts/fetch_embed_model.py · docs/{plugin-setup,SECURITY_POLICY}.md
```
Stack: Python 3.11 + uv · Typer/Rich CLI · python-frontmatter · litellm (ingest) · fastembed (search/link) · pytest/ruff. **0 Neo4j, 0 vector DB** — index.md + hybrid search đủ ở quy mô vừa.

**Mặt tiền web `web/` (Next.js 15 + React 19, `localhost:8765`, mặt tiền non-tech):** worker Python THƯỜNG TRỰC `web_bridge.py --serve` (JSON-line stdio trên `globalThis.__sbWorker` — trả giá khởi động 1 lần) ↔ 15 API route (`app/api/*`) ↔ `lib/api.ts`. Tab **Trò chuyện** (`ChatPanel.tsx`) = trí nhớ 3 tầng (verbatim + nén hồi quy async + vault) + 4 chế độ (chat/study/research/plan) + **2 toggle nâng cao OPT-IN**: 🔎 **Đa bước** (`multihop`→`answer_multihop`, có `history`) · 🎯 **Chính xác cao** (`rerank`→CE re-rank). Peek link (`PeekPanel`), tạo note 7 loại từ mẫu (`QuickAdd`→`web_bridge` chỉ ghi `Daily/`+`Notes/`, guard chống traversal). Giải thích toàn bộ từng phần + nguồn: [`docs/GIAI-THICH-TOAN-BO-DU-AN.md`](docs/GIAI-THICH-TOAN-BO-DU-AN.md).

## 3. Lệnh

```bash
uv sync --extra ai                   # base + litellm + fastembed
uv run sb setup                      # WIZARD non-tech (1 lệnh): chọn AI + dán key → tự ghi .env, tải model, MERGE MCP config (không đè server khác), CÀI Obsidian + Claude Desktop (winget, hỏi trước) + mở vault trong Obsidian, tạo shortcut desktop. Bootstrap: CAI-DAT.bat (double-click, gọi scripts/install.ps1: tự cài uv → sync → setup)
uv run sb init --create              # PARA + _Atomic + _Wiki
uv run sb validate                   # kiểm YAML note raw (bỏ qua _Wiki)

uv run sb capture url|commit|rss|meeting <...>   # → 00_Inbox (raw, immutable)
uv run sb capture file <path>        # .docx/.xlsx/.pptx (stdlib) + .pdf (cần --extra pdf) → 00_Inbox
uv run sb radar crawl --days 7 --enrich  # hút tin SÁT NGÀY, CHỈ AI/IT (--all-topics=lấy tất cả; dedup, lọc 7 ngày, tải feed song song --concurrency, retry-backoff, --max 0=không giới hạn) → 00_Inbox (0 LLM)
uv run sb radar enrich --min 400     # tin ngắn → fetch lại trang gốc (retry-backoff + --sleep lịch sự giữa các fetch, học MediaCrawler) lấy nội dung đầy đủ (ghi 00_Inbox)
uv run sb radar notes --limit 0      # Gemini GOM tin (theo lô ≤60/call) → 2 LỚP/chủ đề: 'Radar — X' (Điểm chính, chắt lọc) link sang 'Radar — X (chi tiết)' (bản đầy đủ); CHỈ thông tin; chủ đề cũ CẬP NHẬT gộp nguồn; nguội >60d → archived; + 'Bảng tin nổi cộm' decay theo tuổi
uv run sb radar terms --days 7       # word-cloud bản chữ (0 LLM): thuật ngữ/cụm-2-từ nổi bật trong tiêu đề tin → định lượng bổ trợ note LLM (cũng nhúng vào 'Bảng tin nổi cộm')
uv run sb radar dedupe --threshold 0.85  # tìm chủ đề TRÙNG NGHĨA (cosine, 0 LLM) → đề xuất gộp để DUYỆT (DRY-RUN, không ghi)
uv run sb radar merge "<GIỮ>" "<GỘP>" [--apply]  # nửa APPLY của dedupe: GỘP 2 chủ đề trùng (zero-loss, 0 LLM) — union Điểm chính+nguồn+chi tiết cả 2 lớp, redirect [[link]] khắp _Wiki (ghi keep+xoá drop XONG mới redirect → self-link trong body hút vào không gãy), xoá bản trùng, reindex. Duyệt cặp trước (bỏ cặp liên-quan-nhưng-khác-scope). DRY-RUN mặc định
uv run sb radar autolink [--apply]   # nối [[wikilink]] TỪ KHOÁ giữa trang radar kiểu Wikipedia (alias 0-LLM + cascade T0/T1; tự chạy trong `radar notes`); DRY-RUN mặc định
uv run sb radar relink [--apply]     # DỌN link LLM tự bịa trong body ([[Tin N]]/[[arXiv:ID]]) → [[raw-slug]] THẬT (0 LLM): số→file theo digest, arXiv→note chứa ID, không map→bỏ link. ROOT-CAUSE fix (tự chạy cuối `radar notes` → nightly hết tạo link gãy); kiểm chứng radar-vault 17→0 broken. DRY-RUN mặc định
uv run sb radar concepts [--cap 10] [--apply]  # TỰ XÂY trang khái niệm (LLM): concept/entity tái xuất trong radar mà CHƯA có trang → LLM tự tra (từ tin radar + kiến thức, KHÔNG web) → trang ĐẦY ĐỦ ở vault CÁ NHÂN (type=concept, status=draft) + STUB trỏ obsidian:// ở radar (để [[title]] trong radar resolve) → autolink 2 kho. Concept ĐÃ CÓ → bỏ qua (autolink title-match tự nối). 'Không biết thì tự xây, có rồi thì link tới'. concepts.py. DRY-RUN mặc định; cần model gemini (SB_LLM_CHEAP) vì .env=antigravity. Chạy đêm tự động: scripts/nightly.ps1 (crawl→notes→prune-links→concepts→dream) + scripts/schedule-nightly.ps1 (đăng ký Windows Task Scheduler 02:00)
uv run sb radar prune-links [--min-df 4] [--apply]  # DỌN link SAI do alias PHỔ THÔNG (0 LLM): 1 trang tin lẻ nhận từ-khoá CHUNG ('AI Agent'/'NVIDIA'/'An ninh mạng') làm alias → cascade nối MỌI lần nhắc về đúng tin đó (bấm khái niệm ra 1 tin lạc). Gỡ alias df≥min_df khỏi frontmatter + unlink [[Radar — X|từ-chung]]→chữ thường (GIỮ Nguồn/Chi tiết/Liên quan). Kiểm chứng: radar-vault gỡ 110 link sai+346 alias/186 trang → re-audit 0. CHỐNG TÁI DIỄN: build_alias_index (wikilink.py) đã df-filter alias KHÔNG-phải-tiêu-đề (title luôn giữ → vault cá nhân 0 hồi quy). DRY-RUN mặc định
uv run sb wiki ingest <note>         # raw → LLM tổng hợp → trang wiki + index + log (cần LLM)
uv run sb wiki ingest <note> --verify  # WiCER: probe→pin fact mất→recompile (≤2 vòng, chống mất fact; tốn thêm token)
uv run sb wiki query "<câu hỏi>"     # index-first hybrid search → trang liên quan (k=8, tìm rộng)
uv run sb wiki ask "<câu hỏi>" [--mode auto|qa|news|deepdive|daily|compare|decision] [--multihop]  # truy hồi (k=8) + LLM trả lời theo MẪU BÁO CÁO phù hợp (auto=đoán từ câu hỏi): qa (TL;DR→chi tiết→nguồn→độ tin) · news (bản tin: điểm nóng/xu hướng) · deepdive (đào sâu: góc nhìn/đánh đổi/khoảng trống) · daily (báo cáo ngày, tự nhồi log.md+trang mới) · compare (bảng so sánh) · decision (khuyến nghị+rủi ro). Mọi mẫu trích nguồn [[...]] từng ý (cần LLM). `--multihop`: COMPOSITIONAL retrieval (search→read→đi theo [[link]]→sufficiency→replan, Tmax=15/patience=3/k=5, search-first vs browse-first) cho câu ĐA-HOP — LLM-Wiki SOTA arXiv 2605.25480. Chọn trang frontier theo BANDIT (relevance·(1−trùng)+UCB khám phá, 0 LLM — arXiv 2510.18633) → tiêu budget khôn hơn FIFO, giảm đọc trùng. **WEB:** bật qua toggle 🔎 "Đa bước" ở tab Trò chuyện (kèm `history` → hiểu câu tiếp nối; trả `steps`/`strategy`)
uv run sb wiki errorbook [--fix]     # ERROR BOOK (SOTA evolvability): giữ sổ lỗi bền (7 loại: dangling/incomplete/malformed-ref/unseen-overwrite/index-inconsistency/unsupported-fact/contradiction) + biến lỗi lặp thành LUẬT nhét vào prompt ingest lần sau (constraint injection → LLM ngừng lặp lỗi). discover→constrain→inject→verify→close (0 LLM). `--fix`=Layer-1 an toàn (rebuild index, KHÔNG xoá dangling)
uv run sb wiki search "<từ khoá>"    # BM25 + cosine trên _Wiki + thưởng KHỚP-TIÊU-ĐỀ (tìm đúng "trang tên nó") + prior RECENCY nhẹ (mới hơn nhỉnh, KHÔNG lấn relevance); tokenizer lọc stopword Việt+Anh → chính xác cho query tiếng Việt + PPR LIÊN TƯỞNG trên đồ thị [[link]] sẵn có (kiểu HippoRAG-2, graph_boost mặc định bật, 0 LLM — trang được hit đầu trỏ tới nổi lên; đo golden: không thụt lùi, nhắm câu bản-đồ/đa-hop) + RERANKER cross-encoder OPT-IN (env SB_RERANKER=1 HOẶC tham số `rerank=True` — WEB: toggle 🎯 "Chính xác cao" ở tab Trò chuyện): re-score cửa sổ top-20 bằng CE query↔trang — đo HotpotQA 81→91 hit@1, 77→83.2 recall@5 (docs/eval/bench-rerank-hotpot.md); MẶC ĐỊNH TẮT vì +2–4s/câu trên CPU + CE MiniLM thiên tiếng Anh (VI/JA đã bão hoà); lỗi/offline → giữ nguyên thứ tự hybrid
uv run sb wiki persona               # tổng hợp HỒ SƠ CHỦ NHÂN từ chính vault (trang + note thô) → _meta/_Persona.md; load_persona tiêm vào mọi câu trả lời → AI 'trở thành' bạn (cần LLM; --show để xem)
uv run sb wiki index                 # sinh lại _Wiki/_meta/index.md
uv run sb wiki dream                 # Nightly Dreaming: weak-tie (giống nhưng chưa nối) + nguồn quên + coverage (0 LLM)
uv run sb wiki dream --write-insights 3  # + sinh 3 trang Insight draft từ weak-tie hàng đầu (cần LLM, không thì stub)
uv run sb wiki autolink              # quét cả vault: nhắc tên/alias trang chưa [[link]] → tự gắn (DRY-RUN; --apply để ghi)
uv run sb wiki autolink --semantic   # + cổng ngữ nghĩa: chỉ nối khi ngữ cảnh gần nghĩa trang (chính xác hơn, 0 LLM)
uv run sb wiki link [<trang>] [--apply]  # CASCADE auto-wikilink: T0 từ-điển alias Aho-Corasick (đa ngữ) → T1 margin-rule; nhập nhằng → link-review.md. DRY-RUN diff mặc định (cần --extra ai)
uv run sb wiki alias-index           # xây từ-điển alias (title + aliases đa ngữ) cho cascade T0 → báo số alias + collision (nhập nhằng)
uv run sb wiki dedupe --threshold 0.92  # trang wiki TRÙNG NGHĨA (cosine, 0 LLM) → đề xuất gộp để DUYỆT (DRY-RUN; kiểm chứng E2: bắt 26/26 bản trùng, 0 oan)
uv run sb wiki lint                  # orphan/broken/stale/missing-xref/mâu thuẫn/write-back/thiếu-aliases-summary/review_by-quá-hạn
uv run sb wiki gate [--quiet]        # CỔNG pre-commit (0 LLM): exit 1 nếu _Wiki có [[link]] gãy / case-collision → git hook `.githooks/pre-commit` (bật 1 lần: `git config core.hooksPath .githooks`, wizard tự làm) CHẶN commit rác. Fail-open khi thiếu dep; bỏ qua khẩn: `git commit --no-verify`
uv run sb wiki consolidate [<trang>] [--apply]  # DỌN trang bị LẶP/PHÌNH (nhiều '## Cập nhật' cùng khái niệm — di sản merge_page append cũ): LLM gộp thành 1 trang mạch lạc, HOẶC TÁCH thành nhiều note nhỏ liên kết (đủ nhỏ cho model yếu) — GIỮ mọi fact/số liệu/công thức/[[link]]. DRY-RUN mặc định. (merge_page nay 0-LLM novel-only → không phình mới; đây dọn bản cũ)
uv run sb wiki archive <trang>       # chuyển trang vào _Wiki/archive/ + status=archived → LOẠI khỏi retrieval (KHÔNG xoá, giữ lịch sử) — temporal hygiene
uv run sb wiki measure --report      # tỷ lệ tái sử dụng + recall + latency + CHI PHÍ NHẬP LIỆU↔hiệu quả (raw/trang, nguồn/trang, đòn bẩy) → docs/measurement-report.md
uv run sb link <note>                # gợi ý note liên quan (cosine, 0 LLM)
uv run sb eval qa [--full]           # EVAL H2: recall@k A1 (naive RAG chunk raw) vs A2 (compiled wiki) trên golden set → docs/eval/report.md (0 LLM). Kiểm chứng vault (23 câu golden): A2 95.7% vs A1 34.8% (kể cả A1-hybrid & A1-hybrid+reranker ≤34.8% → gap là PARADIGM, không phải retrieval). `--full` = so ĐA GÓC ĐỘ: recall@k theo k∈{1,3,5,8} + độ trễ (build/p50/p95) + nén corpus (chunk/trang) + dư thừa + CHI PHÍ (RAM index + phép cosine/câu + LLM$ 1-lần) + QUY MÔ (nhân ảo ×N → A1 nở tuyến tính, A2 phẳng) + stress nhiễu bản-trùng deterministic (H3: A1 tụt −20pp, A2 phẳng)
uv run sb eval bench --n 200 [--rerank]  # BENCHMARK CÔNG KHAI (HotpotQA đa-hop EN + XQuAD-vi + JSQuAD-ja; --sets chọn bộ — TyDiQA-GoldP KHÔNG có ja): ablation 5 arm retrieval (dense/bm25/hybrid-prod/RRF/RRF+title) cùng stack với wiki.search → docs/eval/bench-public.md (0 LLM); --rerank thêm arm thứ 6 hybrid+rerank (CE). Scoring dùng numpy matmul + BM25 prep 1 lần (nhanh 35× phần tính điểm, parity với bản cũ). Tiếng Nhật 2026-07-20: hybrid 91.0 hit@1/0.934 MRR — dense mpnet YẾU (51.5) nhưng BM25 bigram CJK gánh, fusion vẫn đứng. RERANKER 2026-07-20: hybrid+rerank 91.0 hit@1/83.2 recall@5 trên Hotpot (+10pp/+6.2pp vs hybrid) — nâng đa-hop EN rõ, opt-in. Kiểm chứng 2026-07-19: hybrid-prod THẮNG RRF cả 2 bộ (Hotpot 77% recall@5 vs 74%; XQuAD-vi MRR 0.973) → giữ công thức; điểm yếu là DENSE (bm25>dense cả 2 bộ) → ĐÃ kiểm chứng hướng nâng cấp: chạy lại với SB_EMBEDDING_MODEL=Qwen3-0.6B + SB_BENCH_EMBED_BATCH=4 → dense 83.0 hit@1 VƯỢT bm25, hybrid 85.0/MRR 0.901 (docs/eval/bench-qwen3.md, 39 phút CPU) — chất lượng thắng nhưng CPU 3.5× chậm. NÂNG CẤP 2026-07-21: EmbeddingGemma-300M int8 THẮNG cả mpnet LẪN Qwen3 EN+JA (dense EN 74.5→91.0, JA 51.5→75.5 hit@1, nâng cả hybrid) chỉ chậm ~20% → ĐÃ thành MẶC ĐỊNH (docs/eval/bench-embeddinggemma.md); mpnet/Qwen3 còn opt-in
uv run sb eval multihop              # A/B BANDIT vs FIFO cho multi-hop (arXiv 2510.18633): recall@budget của gold PAGE + hạng gold + độ TRÙNG trang đọc (0 LLM, traverse thuần) → docs/eval/multihop-report.md. Kiểm chứng: bandit ≥ FIFO (recall/rank bằng, trùng THẤP hơn 0.572<0.582) trên golden single-hop; lợi ích rõ hơn ở câu đa-hop
uv run sb eval golden --n 20         # LLM sinh NHÁP golden set từ vault (câu hỏi + gold_notes) → duyệt tay rồi eval
uv run sb eval noise --level 50      # sinh vault NHIỄU (paraphrase + distractor) cho ablation H3 (cần LLM)

uv run pytest && uv run ruff check .   # luôn chạy trước khi báo "done"
```
MCP tools: `read_brain` `reflect_to_brain` `save_learning` `list_notes` `wiki_ingest` `wiki_query` `wiki_ask` `wiki_read` `wiki_save` `wiki_update` `wiki_supersede` `wiki_lint` `wiki_dream` `capture_from_url` `capture_file`. (`wiki_read`=compositional multi-hop: đọc full trang + [[link]] RA để agent ĐI THEO qua nhiều trang — LLM-Wiki SOTA.)

> **Chủ động dùng MCP (v4.1):** mô tả tool TỰ NHẬN DIỆN vault (tech-radar='tin công nghệ/AI mới nhất' vs secondbrain='kiến thức cá nhân') → agent chọn đúng server khi hỏi "gần đây có gì mới". `wiki_ask(question, mode)` trả `report_template` (mẫu đúng loại) + `pages` để agent ĐIỀN theo mẫu (giữ bảng, trích [[nguồn]]) — nên client nào cũng "chịu dùng template" khi báo cáo, không cần LLM server-side. **CẢ `read_brain`/`wiki_query`** cũng tự nhồi `report_template` + `report_hint` khi câu hỏi dạng báo cáo (detect_mode≠qa) → dù agent gọi tool tra-cứu thay vì `wiki_ask` vẫn nhận mẫu để điền. Báo cáo: read_brain tra RỘNG hơn (k=8) + `deprioritize_noise` đẩy trang meta (cáo phó/sự kiện/tuyển dụng) xuống cuối → dẫn bằng TOOLS/AI/công nghệ mới (đúng mối quan tâm chủ nhân).

> **Memory Evolution (v4.0, A-MEM/Mem0):** `wiki_save` trả `decision` (add/update/noop) + `auto_linked` (tự nối 2 chiều trang giống nhau). Khái niệm đã có trang → `wiki_update` (BỔ SUNG, không ghi đè; `contradicts=` để gắn cờ ⚠️ Mâu thuẫn) thay vì tạo trùng. Claim cũ SAI → `wiki_update`/`wiki_supersede` đưa claim cũ vào `## Đã thay thế (lịch sử)`. Cả hai trả `review_neighbors` (trang trỏ tới trang vừa đổi → rà lại = cập nhật bộ nhớ lan toả).

## 4. Workflow (chi tiết ở `_Wiki/_meta/_SCHEMA.md`)

- **Ingest**: đọc nguồn raw (KHÔNG sửa) → tổng hợp vào trang concept (TÍCH HỢP, không chép) → gắn cờ `> ⚠️ Mâu thuẫn:` nếu trái claim cũ → cập nhật `index.md` → append `log.md` (`## [date] ingest | <nguồn>`).
- **Query**: đọc `index.md` trước → drill trang liên quan → trả lời **kèm trích nguồn** `[[...]]` → câu trả lời giá trị thì lưu thành trang wiki mới (đừng để trôi vào chat).
- **Lint**: định kỳ `sb wiki lint` — orphan, broken link, stale, thiếu cross-reference. Đề xuất câu hỏi/nguồn mới.

## 5. Quy ước

- Trang wiki: frontmatter `type/tags/sources/updated/status/source_count` (xem `_SCHEMA.md`). Tên trang ngôn ngữ tự nhiên, **không trùng** slug note raw.
- Link wiki↔wiki: `[[Tên Trang]]`. Trích nguồn raw: `[[slug|Nhãn đọc được]]`.
- Code: mọi LLM qua `llm.complete()`; embedding qua `embeddings.embed()`; đọc note qua `vault_io`. Import dep nặng lười (trong hàm). Type hints + pass `ruff`. Pipeline idempotent.
- **Multi-AI routing (dùng NHIỀU AI, không khoá 1 model):** `llm.complete(prompt, task=...)` route theo việc → `Settings.model_for(task)`. `task="compile"` (SB_LLM_COMPILE, suy luận nặng: ingest/persona/answer/verify — nên Claude) · `task="cheap"` (SB_LLM_CHEAP, batch rẻ: radar gom tin/tích-hợp — nên Gemini Flash) · `task="privacy"` (SB_LLM_PRIVACY, note nhạy cảm/offline — nên Ollama local) · `task="default"` (SB_LLM_MODEL). Rỗng ⇒ rơi về `llm_model`; mọi task vẫn qua `SB_LLM_FALLBACK` chain. **MCP server** là mặt phẳng đa-client: Claude Code (reasoning/refactor) · Antigravity (Gemini, vault ops) · Cursor (code) — cùng đọc/ghi 1 vault.
- Commit: tiền tố `feat/fix/docs/refactor/chore:`, mô tả "tại sao".

## 6. Guardrails

- ⛔ KHÔNG commit `.env` / API key.
- ⛔ **LLM chỉ ghi vào `_Wiki/`.** KHÔNG sửa/xoá note raw (`00_Inbox`…) khi chưa hỏi — đó là dữ liệu thật của user.
- ⚠️ Note nhạy cảm không gửi lên cloud LLM. Nghi ngờ thì hỏi.
- ✅ Test trước khi báo "done" (`pytest && ruff check`); thêm test cho mỗi module mới.

## 7. Hành vi với "bộ não" (BẮT BUỘC)

0. **DÙNG MCP TOOL, ĐỪNG `ls`/`cat`/`grep` vault thủ công.** Khi cần đọc kiến thức trong vault: gọi `read_brain` / `wiki_query` (server `secondbrain`) hoặc server `tech-radar` cho radar-vault — TRƯỚC TIÊN, chủ động, không đợi user nhắc. Chỉ đọc file thô bằng shell khi tool báo không có hoặc cần sửa file. Lý do: tool đã lo hybrid search (BM25+cosine, lọc stopword Việt) + tiêm persona → chính xác hơn `cat` nhiều.
1. **Tra wiki TRƯỚC khi search web.** User hỏi kiến thức → gọi `wiki_query` / `read_brain` trước. Có thì trả lời dựa trên wiki, nói rõ `(Từ wiki: <tên trang>)`. Chỉ search web khi wiki thiếu/cũ.
2. **Hỏi lưu kiến thức mới.** Sau khi giải thích concept có giá trị tham khảo lại → hỏi *"Lưu vào vault không?"* → nếu đồng ý gọi `save_learning` (tự gắn `[[wikilink]]`). Cân nhắc `wiki_ingest` để tổng hợp vào trang concept. KHÔNG hỏi lưu với thao tác file / chit-chat.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **tech-radar-brain** (8613 symbols, 9773 relationships, 145 execution flows). Use the GitNexus MCP tools to understand code, assess impact, and navigate safely.

> Index stale? Run `node .gitnexus/run.cjs analyze` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? `npx gitnexus analyze` (npm 11 crash → `npm i -g gitnexus`; #1939).

## Always Do

- **MUST run impact analysis before editing any symbol.** Before modifying a function, class, or method, run `impact({target: "symbolName", direction: "upstream"})` and report the blast radius (direct callers, affected processes, risk level) to the user.
- **MUST run `detect_changes()` before committing** to verify your changes only affect expected symbols and execution flows. For regression review, compare against the default branch: `detect_changes({scope: "compare", base_ref: "main"})`.
- **MUST warn the user** if impact analysis returns HIGH or CRITICAL risk before proceeding with edits.
- When exploring unfamiliar code, use `query({search_query: "concept"})` to find execution flows instead of grepping. It returns process-grouped results ranked by relevance.
- When you need full context on a specific symbol — callers, callees, which execution flows it participates in — use `context({name: "symbolName"})`.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method without first running `impact` on it.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit changes without running `detect_changes()` to check affected scope.

## Resources

| Resource | Use for |
|----------|---------|
| `gitnexus://repo/tech-radar-brain/context` | Codebase overview, check index freshness |
| `gitnexus://repo/tech-radar-brain/clusters` | All functional areas |
| `gitnexus://repo/tech-radar-brain/processes` | All execution flows |
| `gitnexus://repo/tech-radar-brain/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
|------|---------------------|
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->
