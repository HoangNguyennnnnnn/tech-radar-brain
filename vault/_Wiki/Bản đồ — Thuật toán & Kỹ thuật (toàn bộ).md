---
aliases:
- Thuật toán
- Algorithms
- Bản đồ thuật toán
source_count: 0
sources: []
status: draft
tags:
- type/moc
- project/algorithms
type: moc
updated: '2026-09-18'
---

# Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)

> MOC liệt kê **MỌI thuật toán/kỹ thuật** trong project — bản chất (1–2 câu) · file/hàm · cách dùng.
> Đọc kèm [[Bản đồ — Kiến trúc kỹ thuật]] (module) và [[Hướng dẫn — Lệnh & MCP tools]] (lệnh).
> Nguyên tắc chung: **0 [[Neo4j]], 0 [[Vector Database|vector DB]]** — markdown + [[Thuật toán — Hybrid Search|hybrid search]] đủ ở quy mô vừa; mọi
> pipeline **idempotent**; dep nặng import lười; mọi LLM qua `llm.complete(task=...)`.

## 1. Truy hồi (Retrieval) — `wiki.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **[[Thuật toán — Hybrid Search|Hybrid Search]]** | Điểm = 0.5·[[Cosine similarity|cosine]] + 0.5·[[Thuật toán — BM25|BM25]] (chuẩn hoá [0,1]) + thưởng tiêu đề + prior recency + [[Thuật toán — Graph Boost (PPR)|graph boost]]. Trang 0 khớp chữ bị loại. Xem [[Thuật toán — Hybrid Search]] | `search()` | `sb wiki search "..."` |
| **[[Thuật toán — BM25|BM25]]** | Xếp hạng lexical: `idf·tf(k1+1)/(tf+k1(1−b+b·dl/avgdl))`, k1=1.5, b=0.75. Bắt khớp từ chính xác | `search()` | (trong hybrid) |
| **[[Cosine similarity]]** | Đo ngữ nghĩa: góc giữa 2 vector embedding, chuẩn hoá rồi matmul (numpy). Xem [[Cosine similarity]] | `search()`, `linking` | (trong hybrid) |
| **Title-match bonus** | +0.20·(tỷ lệ từ query có trong tiêu đề) → tìm đúng "trang tên nó" | `search()` | tự động |
| **Recency prior** | +0.10·recency (decay nửa đời 180 ngày) → trang mới nhỉnh, KHÔNG lấn relevance | `search()` | tự động |
| **[[Thuật toán — Graph Boost (PPR)|Graph boost]] ([[Thuật toán — Graph Boost (PPR)|PPR]])** | +0.15·[[Thuật toán — Graph Boost (PPR)|Personalized PageRank]] trên đồ thị wikilink từ seed top-8 (kiểu [[Thuật toán — Graph Boost (PPR)|HippoRAG]]-2): trang được các hit đầu TRỎ tới nổi lên. Trí nhớ liên tưởng | `search(graph_boost=)` | mặc định bật |
| **[[Thuật toán — Reranker (Cross-Encoder)|Cross-encoder]] [[Thuật toán — Reranker (Cross-Encoder)|Reranker]]** | Re-score cửa sổ top-20 bằng CE MiniLM query↔trang. Hotpot 81→91 hit@1. Opt-in (CPU +2–4s, thiên tiếng Anh) | `search` | `SB_RERANKER=1` |
| **RRF fusion** | Reciprocal Rank Fusion: gộp bảng xếp hạng bằng `Σ 1/(k+rank)`. Arm so sánh trong bench | `eval.py` | `sb eval bench` |
| **Query (search + index bù)** | [[Thuật toán — Hybrid Search|Hybrid search]] xếp hạng; `index.md` (summary) chỉ BÙ trang search sót, xếp sau; `full_body` nhét thân trang cho LLM | `query_context()` | `sb wiki query` |
| **Stopword-filter tokenizer** | Lọc stopword Việt+Anh + tách bigram CJK (tiếng Nhật) → query tiếng Việt/Nhật chính xác | `_tok()` | tự động |

## 2. Đa-hop (Compositional Retrieval) — SOTA arXiv 2605.25480

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **Compositional [[Thuật toán — Multi-hop & Bandit|multi-hop]]** | search → read full trang → ĐI THEO wikilink RA → kiểm "đủ chưa" (sufficiency) → replan. Tmax=15, patience=3. Browse-first (câu mở) vs search-first (có thực thể) | `answer_multihop()`, `wiki_read()` | `sb wiki ask --multihop` |
| **[[Thuật toán — Multi-hop & Bandit|Bandit frontier]]** | Chọn trang kế tiếp theo `relevance·(1−trùng)+UCB` (khám phá) thay FIFO → tiêu budget khôn hơn, giảm đọc trùng (arXiv 2510.18633) | `answer_multihop` | tự động khi `--multihop` |

## 3. Embedding — `embeddings.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **[[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]]-300M int8** (mặc định) | Chạy THẲNG onnxruntime (không qua fastembed): tokenize → last_hidden → **mean-pool → 2 Dense [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]] → normalize** = `sentence_embedding`. Cache model GHIM repo (`.fastembed_cache/`, KHÔNG %TEMP%) | `_gemma()` | tự động |
| **[[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]]-256** | Cắt vector 768→256 chiều gần như không mất chất → nhẹ 3× | `_gemma()` | tự động |
| **embed_cached** | Cache đĩa theo key gồm **tên model** → đổi model tự re-embed, không lẫn vector khác chiều | `embed_cached()` | tự động |
| **mpnet / Qwen3** (opt-in) | mpnet đa ngữ (nhanh ~20%, chất kém hơn) · Qwen3-0.6B (đa-hop EN mạnh, CPU 3.5× chậm) | routing | `SB_EMBEDDING_MODEL=...` |

## 4. Auto-wikilink (Cascade) — `wikilink.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **T0 — Aho-Corasick** | Từ-điển alias (title+aliases đa ngữ) khớp O(n) toàn văn; mask code/frontmatter/link giữ-offset; boundary `\p{L}` (Latin cạnh CJK/kana vẫn nối 'GPTは'); full-width ＧＰＴ↔GPT; CJK longest-match. 1 candidate → auto-link | `build_alias_index()`, `run()` | `sb wiki link` |
| **T1 — margin-rule** | ≥2 ứng viên → so [[Cosine similarity|cosine]] ngữ-cảnh vs profile mỗi trang; cách biệt đủ → link, không → **gray** (chờ duyệt ở `link-review.md`) | `run()` | tự động |
| **Cổng ngữ nghĩa (gate)** | BẮT BUỘC mọi link: [[Cosine similarity|cosine]] ngữ-cảnh↔trang ≥ gate mới nối (chống alias đa nghĩa) | `run(gate=)` | `--semantic` |
| **[[Thuật toán — Cascade Auto-Wikilink & df-filter|df-filter]]** ⭐MỚI | Alias **KHÔNG-phải-tiêu-đề** xuất hiện ở > df_cap thân trang (từ chung '[[AI Agent]]'/'[[NVIDIA]]') → LOẠI khỏi automaton (không nối về 1 trang tin lẻ). **Tiêu đề luôn giữ** → vault cá nhân 0 hồi quy. Xem [[Thuật toán — Cascade Auto-Wikilink & df-filter]] | `build_alias_index()` | tự động |
| **backfill_aliases** | Suy alias 0-LLM từ tiêu đề trang cũ; df-cap 2 mức (brand 25% / plain 8%) chống từ-vựng-chung; bỏ alias bị ≥3 trang tranh | `radar.backfill_aliases()` | tự chạy trong `radar notes` |

## 5. Tech-Radar — `radar.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **Crawl + dedup** | Hút RSS/Atom song song (retry-backoff); dedup theo **ledger link 'đã thấy'** (giữ 5000 gần nhất theo RECENCY, không bảng chữ cái); lọc `--days`; `_is_relevant` chỉ giữ AI/IT | `crawl()` | `sb radar crawl --days 7` |
| **2-lớp note** | Mỗi chủ đề: note TÓM TẮT (Điểm chính) ↔ note CHI TIẾT (kho tích luỹ). Gemini gom theo lô ≤60 tin | `radar notes` | `sb radar notes` |
| **Khớp chủ đề ổn định** | Chủ đề tái xuất → [[Cosine similarity|cosine]] khớp về note CŨ (chống phình/trùng), định danh ổn định | `_match_existing_topic()` | tự động |
| **Tích hợp zero-loss** | Cập nhật CHI TIẾT: LLM hợp nhất mới vào cũ + **guard union** (không mất fact) thay vì ghi đè | `_integrate_detail` | tự động |
| **Tách/lưu trữ khi phình** ⭐MỚI | Note chi tiết vượt 16k ký tự → dồn phần CŨ sang trang '… — lưu trữ (chi tiết)' (archived, zero-loss), giữ phần mới. Xem [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)\|Vòng đời tri thức]] §5 | `_roll_detail_archive()` | tự động |
| **Term trends** | Word-cloud bản chữ (0 LLM): thuật ngữ/cụm-2-từ nổi bật trong tiêu đề | `radar terms` | `sb radar terms` |
| **Dedupe** | Tìm chủ đề TRÙNG NGHĨA ([[Cosine similarity|cosine]] ≥0.85, 0 LLM) → đề xuất gộp (dry-run) | `radar dedupe` | `sb radar dedupe` |
| **Merge zero-loss** | Gộp 2 chủ đề trùng: union Điểm chính+nguồn+chi tiết + **redirect wikilink khắp vault** (ghi keep+xoá drop XONG mới redirect → self-link không gãy) | `merge_topics()` | `sb radar merge "A" "B" --apply` |
| **Relink** | Dọn link LLM tự bịa (dạng `Tin N` / `arXiv:ID`) → `raw-slug` thật (0 LLM) | `relink_pages()` | `sb radar relink` |
| **[[Thuật toán — Prune Generic Links|Prune generic links]]** ⭐MỚI | Gỡ link SAI do alias PHỔ THÔNG: unlink link nhãn-từ-chung + xoá alias df≥min_df (giữ Nguồn/Chi tiết/Liên quan). Xem [[Thuật toán — Prune Generic Links]] | `prune_generic_links()` | `sb radar prune-links --apply` |
| **[[Thuật toán — Radar Concept Auto-Builder|Concept auto-builder]]** ⭐MỚI | Concept nổi trong radar mà CHƯA có trang → LLM tự tra → trang đầy đủ ở vault cá nhân + stub radar → autolink. Xem [[Thuật toán — Radar Concept Auto-Builder]] | `concepts.grow_concepts()` | `sb radar concepts --apply` |

## 6. Memory Evolution (A-MEM / Mem0) — `wiki.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **resolve_action** | Quyết định **ADD / UPDATE / NOOP** trước khi ghi (khái niệm đã có trang? → tránh trùng) | `resolve_action()` | tự động khi `wiki_save` |
| **merge_page** | UPDATE an toàn: BỔ SUNG section có ngày, KHÔNG ghi đè; chỉ bỏ H1 lặp tiêu đề (không nuốt `##`) | `merge_page()` | `wiki_update` |
| **supersede_claim** | Claim cũ SAI → thay ở thân chính, đưa cũ vào `## Đã thay thế (lịch sử)` (giữ provenance) | `supersede_claim()` | `wiki_supersede` |
| **evolve_neighbors** | Tự nối 2 chiều tới trang giống nhất chưa nối → đồ thị tự dày (Case 7) | `evolve_neighbors()` | tự động |
| **pages_referencing** | Trang trỏ tới trang vừa đổi → rà lại (lan toả bộ nhớ, Case 8) | `pages_referencing()` | `review_neighbors` |

## 7. Compile / Ingest — `wiki.py`, `errorbook.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **Phân rã đa-trang** | 1 nguồn raw → NHIỀU trang concept/entity liên kết chéo (Karpathy: "1 nguồn chạm 10-15 trang") | `ingest()` | `sb wiki ingest` |
| **WiCER verify** | probe câu hỏi → phát hiện fact MẤT khi tổng hợp → pin lại → recompile (≤2 vòng, chống mất fact) | `ingest(verify=True)` | `--verify` |
| **Error Book** | Sổ lỗi BỀN 7 loại; discover (0 LLM) → **constraint injection** (nhét luật vào prompt ingest) → LLM ngừng lặp lỗi → verify_close | `errorbook.py` | `sb wiki errorbook` |
| **Constraint injection** | Lỗi lặp → biến thành LUẬT ngôn ngữ tự nhiên nhét vào prompt lần sau | `open_constraints()` | tự động |

## 8. An toàn / Riêng tư — `wiki.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **is_sensitive_note** | Quét NỘI DUNG secret (precision-first) → note nhạy cảm không lên cloud LLM | `_has_secret_content` | tự động |
| **PII số thẻ** ⭐MỚI | Luhn checksum + tiền-tố (4/5x/3x/6011…) + hình-dạng → bắt số thẻ, 0 oan (DOI/mảng số không dính) | `_has_card_number` | tự động |
| **Path-[[Thuật toán — Multi-hop & Bandit|traversal]] guard** | Chặn ghi ra ngoài vault (`../../`); web app resolve trong `_Wiki` | `reflect_to_brain`, `vault.readPage` | tự động |

## 9. Nightly / Automation

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **Dream** | weak-tie (trang giống nhưng chưa nối) + nguồn quên + coverage thấp (0 LLM) → gợi ý Insight | `dream()` | `sb wiki dream` |
| **Nightly pipeline** ⭐MỚI | crawl → notes → prune-links → **concepts** → dream, chạy 02:00 mỗi đêm | `scripts/nightly.ps1` | `schedule-nightly.ps1` (1 lần) |

## 10. Eval / Benchmark — `eval.py`

| Thuật toán | Bản chất | File/hàm | Cách dùng |
|---|---|---|---|
| **A1 vs A2** | [[Naive RAG]] (chunk raw + embed) vs compiled-wiki (hybrid + sources) → recall@k. Kiểm chứng: A2 95.7% vs A1 34.8% | `eval qa` | `sb eval qa --full` |
| **H3 noise stress** | Nhồi bản-trùng deterministic → A1 tụt −20pp, A2 phẳng (chứng minh 余分な情報) | `make_noise` | `sb eval qa --full` |
| **Public bench** | HotpotQA (đa-hop EN) + XQuAD-vi + JSQuAD-ja, ablation 5 arm fusion | `bench_public` | `sb eval bench --n 200` |
| **Bandit vs FIFO** | recall@budget của gold PAGE + độ trùng trang đọc | `eval multihop` | `sb eval multihop` |

## 11. Mặt tiền — Web Control Panel ⭐MỚI — `web/`

| Thành phần | Bản chất | Cách dùng |
|---|---|---|
| **Next.js + Python bridge** | Node đọc/ghi thẳng vault markdown (nhanh) + spawn `web_bridge.py` cho việc cần engine (ask/search/ingest). Bind 127.0.0.1 | `cd web && npm run dev` → localhost:8765 |
| **Upload mọi định dạng** | office/pdf → `capture_file`; text (.md/.txt/.csv…) → `capture_text` | tab Thêm nguồn |

## Liên quan
- [[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)]] — bộ não curate ra sao (trùng/nhiễu/cũ/cập nhật/tách)
- [[Bản đồ — Kiến trúc kỹ thuật]] · [[Bản đồ — RAG và Truy hồi]] · [[Bản đồ — Quản lý tri thức]]
- [[Tool — Truy hồi (Search, Query, Ask)]] · [[Tool — Memory Evolution (tổng quan)]] · [[Tool — Ingest & WiCER]]
- [[Hướng dẫn — Lệnh & MCP tools]]

## Đã thay thế (lịch sử)
- [2026-09-18] ~~| **Index-first query** | Đọc `index.md` (summary) tìm trang TRƯỚC, rồi hybrid → gộp; `full_body` nhét thân trang cho LLM | `query_context()` | `sb wiki query` |~~ → | **Query (search + index bù)** | Hybrid search xếp hạng; `index.md` (summary) chỉ BÙ trang search sót, xếp sau; `full_body` nhét thân trang cho LLM | `query_context()` | `sb wiki query` |