# Điểm yếu & Giới hạn của hệ thống (trung thực)

> Tự đánh giá thẳng thắn, KHÔNG tô hồng. Mỗi điểm kèm **bằng chứng** + **cách giảm thiểu**.
> Cập nhật cùng code. Đối chiếu số: [eval/report.md](eval/report.md) · [measurement-report.md](measurement-report.md).

## Tóm tắt (xếp theo mức độ)

| # | Điểm yếu | Mức | Giảm thiểu hiện có |
|---|---|---|---|
| 1 | Golden set nhỏ + **tự-sinh từ chính trang** → số eval LẠC QUAN | 🟡 vừa | ✅ mở rộng 5→23→**40 câu** → recall 87.5% @1 · 100% @3/@5/@8, hạng trang-gold @1 95.0%, MRR 0.971 (report.md). ✅ **2026-09-23: `sb eval raw`** — thước KHÔNG thiên vị: hỏi bằng CHỮ CỦA NGUỒN THÔ, gold = trang trích nguồn đó → phơi ra khoảng cách thật 95% vs **60%** hit@1. Vá bằng `_source_bonus` (BM25 trên nguồn đang được trích → nâng trang biên dịch từ nguồn đó): **60→70% @1 · 72.5→90% @3/@5**, golden KHÔNG tụt (raw-probe-report.md). Vẫn nên phủ temporal/knowledge-update và câu ĐA-HOP thật |
| 2 | So sánh với naive RAG: code baseline ĐÃ GỠ (2026-09-18) | 🟡 vừa | Số cũ (A2 95.7% vs A1/A1-hybrid 34.8% recall@8 — hybrid KHÔNG cứu naive nên gap là PARADIGM) còn trong git history, KHÔNG chạy lại được bằng code hiện tại. Nay đối chiếu bằng **benchmark công khai** (HotpotQA/XQuAD-vi/JSQuAD-ja, bench-public.md) thay cho baseline tự dựng. So với LightRAG/HippoRAG = non-goal (ethos 0 hạ tầng nặng) |
| 3 | Chất lượng truy hồi phụ thuộc 1 embed model | 🟡 thấp | mặc định **EmbeddingGemma-300M** (đa ngữ tốt nhất đã đo — dense EN 74.5→91.0, JA 51.5→75.5 hit@1, docs/eval/bench-embeddinggemma.md); hybrid BM25+cosine + title-boost + PPR; **reranker cross-encoder opt-in `SB_RERANKER=1`** (HotpotQA 81→91, bench-rerank-hotpot.md); mpnet/Qwen3 opt-in |
| 4 | Tự-sửa-lỗi nội dung (fact/mâu thuẫn) cần LLM, opt-in/đắt | 🟠 vừa | Error Book structural 0-LLM chạy nền (0 lỗi mở); Layer-2 fact-check opt-in — ✅ đã giảm dương-tính-giả (nới cửa sổ đối chiếu + prompt bảo thủ) sau khi chạy thử |
| 5 | Chi phí biên dịch LLM + wiki có thể LỖI THỜI so với raw | 🟡 thấp | hash-ledger bỏ nguồn chưa đổi; review_by/archive; ✅ **2026-09-23: lint TỰ PHÁT HIỆN drift** — so sha1 nguồn hiện tại với hash lúc nạp (ledger trước, frontmatter sau) → "NGUỒN ĐÃ ĐỔI sau khi trang biên dịch" + "nguồn chưa NEO hash" (không neo thì mù drift). Nightly chạy `sb wiki lint` để cảnh báo tự nổi lên. Vẫn cần NGƯỜI/LLM quyết định re-ingest (`--force`) hay `enrich` |
| 6 | Quy mô: search O(N trang), index.md phẳng, chưa sharding | 🟠 vừa | ✅ **2026-09-23 đã ĐO ngưỡng đau + hạ hằng số 1/3**: p50 vault 454 trang **1050→719ms**, radar-vault 1.412 trang **2705→1766ms** (profile chỉ đích danh: tokenizer soi CJK từng ký tự bằng vòng lặp Python, YAML parse thuần Python, `resolve()` mỗi trang mỗi query). `sb wiki measure`: 1272→**739ms, đạt target <1000ms**. Dốc vẫn TUYẾN TÍNH ~1,25ms/trang ⇒ ngoại suy 5k trang ≈ **6s/câu** — vẫn cần index phân cấp/sharding trước mốc đó |
| 7 | Multi-hop tốn 1 LLM/bước (sufficiency); thiếu LLM → mù | 🟡 thấp | patience/budget chặn; **bandit chọn trang relevance×diversity+UCB (arXiv 2510.18633)**; ✅ đã vá stop-early: LLM trả rác → coi CHƯA đủ (on_parse_fail=1), không dừng traverse sớm |
| 8 | Provenance: LLM compile/answer, không GUARANTEE grounded | 🟠 vừa | WiCER verify + trích nguồn (link URL gốc) + cờ unverified; ✅ **đường agent cũng bị ĐO** (2026-09-23): `wiki_save` trả `source_coverage` 0-LLM (số chốt trong abstract, công thức, `missing_facts`) → bắt bổ sung/tách khi trang mỏng so với nguồn |
| 11 | Auto-link: luật chính xác-trước (cosine ≥0.62 + gần nhau HAI CHIỀU) bỏ SÓT link đúng bất đối xứng | 🟡 thấp | Đo thật: chặn được link sai (nén ngữ cảnh ⟷ lượng tử trọng số) nhưng cũng loại link đúng kiểu trang-con ⟷ trang-hub (AWQ⟷OBQ 0.559, MiniMax⟷KV-outer 0.616) → những link đó phải do ingest/người thêm. KHÔNG có bộ "dọn link tự động": đo cho thấy cosine giữ link SAI (PagedAttention⟷Mem0 0.661) mà xoá link ĐÚNG → tự động xoá là phá |
| 9 | Hạ tầng: MCP từng fragile; single-user, không khoá ghi | 🟡 thấp | đã fix JSON-RPC; log.md union khi merge |
| 10 | Bảo mật: `is_sensitive_note` là heuristic từ khoá/path | 🟡 thấp | thư mục `secret/` + task=privacy (Ollama local); ✅ **quét nội dung** (private key/API token/`key: <giá-trị>`) + ✅ **PII số thẻ** (Luhn+tiền tố+hình-dạng, 0 oan trên 89+4283 note) → bắt cả note QUÊN gắn nhãn. Còn PII mềm ĐT/CMND (không checksum → dễ oan) |

---

## Chi tiết

### 1–2. Đo lường còn yếu (nghiêm trọng nhất)
- **Golden set mở rộng 5→23 câu** (2026-07-21): 15 single-hop (LLM sinh, gold=trang nguồn, đúng-theo-cấu-trúc) + 3 multi-hop (verify tay: Corrective↔Self-RAG, A-MEM↔Mem0, Agentic↔Modular RAG) + abstention. Eval lại: A2 **95.7%** vs A1 34.8% recall@8; single-hop 100%, **multi-hop 100%**. Mẫu lớn hơn ⇒ số vững hơn, nhưng single-hop vẫn hơi "self-test" (hỏi trang bằng chữ của nó); còn thiếu temporal/knowledge-update.
- **A1 cosine-thuần từng bị nghi là strawman** (thiếu hybrid/rerank). ✅ Đã ném TOÀN BỘ vũ khí retrieval của stack vào baseline: **A1** (cosine) 34.8% = **A1-hybrid** (0.5 cosine + 0.5 BM25, cùng công thức A2) 34.8% ≥ **A1-hybrid+reranker** (thêm CE MiniLM) **30.4%** — rerank còn LÀM TỆ HƠN (CE thiên tiếng Anh hại nội dung Việt) — trong khi **A2 = 95.7%**. ⇒ baseline đã **kịch trần trong-ethos**, gap A1→A2 **không phải** artifact retrieval mà là lợi ích RIÊNG của paradigm compiled-wiki. *Caveat còn lại:* gold_notes là TÊN TRANG wiki (đơn vị của paradigm A2) → thiên vị A2 theo cấu trúc; so với SOTA RAG NGOÀI (LightRAG/HippoRAG) vẫn là **non-goal** có chủ đích (ethos: 0 hạ tầng nặng). Bài SOTA (arXiv 2605.25480) chỉ hơn baseline mạnh **+2…+8 F1** → đừng đọc "×3" như hơn-SOTA tuyệt đối.
- **Recall@5 self-test = 100%** (measurement-report) là **LẠC QUAN**: query trang bằng CHÍNH chữ của nó → gần như luôn trúng. Trên câu hỏi thật lộn xộn sẽ thấp hơn (~70–80%). *Chính report đã tự cảnh báo điều này.*
- ✅ **2026-09-23 — ĐO được cái lạc quan đó:** `sb eval raw` lấy câu hỏi từ **thân note thô** (không từ trang wiki), gold = mọi trang có `sources` trỏ note đó → hỏi kiểu "tôi nhớ câu này trong paper, trang nào đã biên dịch nó?". Kết quả nền: hit@1 **60,0%** (golden tự-sinh: 95,0%) — chênh **35 điểm** chính là thiên vị self-test, đo bằng số chứ không còn là phỏng đoán "~70–80%". Các ca hụt đều cùng một kiểu: chữ nằm trong abstract/phần chưa được nấu, trang wiki diễn đạt lại nên BM25/cosine trượt.
- ✅ **Vá: truy hồi có PROVENANCE** (`_source_bonus`, `retrieval.search(source_weight=0.25)`). Chạy BM25 trên các note thô **đang được trích** (`sources` của trang; ~70 file ở vault cá nhân, radar-vault ghi nguồn trong thân nên tập rỗng → 0 chi phí), rồi cộng điểm cho trang trích nguồn khớp. Trang chỉ khớp NGUỒN vẫn được giữ (khớp nguồn = bằng chứng thật, không phải recency/title kéo lên). Kết quả A/B: raw hit@1 **60→70%**, @3 **72,5→90%**, @5 **77,5→90%**; golden giữ nguyên 87.5/98.8/100/100. Thử `source_weight` cao hơn: 0.35 cho raw@1 77,5% nhưng golden@5 tụt 100→98,8% → chọn **0.25** ở điểm gãy (giữ nguyên đường đã tốt, chỉ vớt ca trượt).
- *Còn lại:* 4/40 câu vẫn hụt ở k=5 — đều là note NHIỀU trang gold (blog/checklist bị chẻ thành nhiều khái niệm), truy hồi trả trang ĐÚNG CHỦ ĐỀ nhưng không phải trang gold; `recall` (đòi ĐỦ mọi trang cùng nguồn) vì thế chỉ 54% @5, đây là thước KHẮT KHE hơn `hit`.

### 3. Truy hồi phụ thuộc 1 embed model
- Mặc định `EmbeddingGemma-300M` (int8 ONNX, đa ngữ tốt nhất đã đo). Reranker cross-encoder **opt-in** (`SB_RERANKER=1` toàn cục, **hoặc toggle 🎯 "Chính xác cao"** trên web cho từng câu) chứ không bật mặc định (CPU +2–4s/câu) → xếp hạng chủ yếu dựa hybrid. Title-boost + BM25 bù phần "trang tên nó", nhưng câu diễn giải/đa nghĩa dễ trượt. mpnet/Qwen3 vẫn opt-in được.

### 4. Error Book: mạnh cấu trúc, yếu nội dung
- 5/7 loại lỗi (dangling/incomplete/malformed/index/…) phát hiện **0 LLM** — tốt, chạy nền mỗi đêm. Nhưng **unsupported_fact + cross_page_contradiction** (lỗi NGỮ NGHĨA) cần LLM (`--verify-facts`), **tốn token → mặc định TẮT**. Nên "self-correction" tự động chủ yếu là vệ sinh link/format, chưa bắt bịa fact.
- Đã CHẠY + REVIEW Layer-2 2 vòng (2026-07-21, `--verify-facts 57`; đã vá cửa sổ đối chiếu 1500→4000/3000→12000 + prompt bảo thủ). Phát hiện **quan trọng**: ~47 cờ trên 24 trang KHÔNG chủ yếu là "bịa" mà là **SYNTHESIS hợp lệ bị gán nhầm** — wiki nối khái niệm NGOÀI vào khung DỰ ÁN ("nền cho Memory Evolution v4.0", "bảng so sánh với Second Brain", "lõi auto-link Ở ĐÂY") → đúng là "không có trong 1 nguồn đó" nhưng chính là **tính năng tổng-hợp-liên-kết-chéo** của LLM-Wiki (đã kiểm chứng AutoGPT.md thật sự có bảng so Second Brain). ⇒ luật `unsupported_fact` "chỉ ghi fact trong nguồn" **XUNG ĐỘT** với sứ mệnh synthesis → KHÔNG auto-inject, giữ Layer-2 TẮT + để người review (một số cờ về số/tên/ngày cụ thể mới đáng soi bịa). Đã xoá cờ nhiễu (0 lỗi mở). *Đây chính là lý do fact-check tự-động khó cho wiki synthesis-first.*
- Trạng thái vệ sinh CẤU TRÚC hiện đã sạch (2026-07-21): Error Book **0 lỗi mở / 42 tổng**, broken-link 0, stale 0, mâu thuẫn 0; 8 "thiếu cross-ref" đã autolink. Nợ còn lại là NGỮ NGHĨA: `unsupported_fact`/`cross_page_contradiction` cần LLM (`--verify-facts`), mặc định TẮT → self-correction tự động chủ yếu vệ sinh link/format, chưa bắt bịa fact. (38 trang draft LLM tự viết vẫn chờ người duyệt — hàng đợi review, không phải lỗi.)

### 5. Chi phí biên dịch + độ tươi
- `ingest` cần LLM ($). Hash-ledger bỏ nguồn KHÔNG đổi, nhưng nếu nguồn đổi nhiều → tốn lại. Wiki là bản "đã nấu" → có thể **lỗi thời** so với raw nếu không re-ingest; `review_by`/archive giảm nhưng không tự phát hiện fact cũ.
- ✅ **2026-09-23 — phát hiện DRIFT (0 LLM):** `lint` so sha1 thân nguồn hiện tại với hash đã neo lúc nạp (ledger `_meta/.ingest_ledger.json` trước, `ingested_hash` trên note sau) → báo đích danh trang nào biên dịch từ BẢN CŨ. Bắt được ca mà 'stale theo NGÀY' mù: note arXiv chỉ-abstract được nâng cấp TOÀN VĂN tại chỗ (ghi đè cả frontmatter nên dấu trên note bay mất — vì vậy phải đọc ledger trước). Kiểm chứng end-to-end trên bản sao vault thật: sửa 1 note thô → lint chỉ ra đúng trang bị ảnh hưởng.
- Phát hiện kèm theo: `save_page` (đường thư viện/CLI) TRƯỚC ĐÂY không đóng dấu nguồn như MCP `wiki_save` → trang do script/CLI ghi làm nguồn 'chưa neo', drift mù vĩnh viễn. Đã sửa: mọi đường ghi đều neo hash; lint có thêm mục 'nguồn chưa NEO hash'.
- **Vẫn là nợ:** phát hiện ≠ tự chữa. Re-ingest cần LLM ($) hoặc `sb wiki enrich` (0 LLM nhưng chỉ dán khối định lượng). Chưa có cơ chế tự chọn trang nào đáng re-ingest theo ngân sách.

### 6. Quy mô
- `search` quét cosine trên MỌI trang active (O(N)); `index.md` là danh sách PHẲNG. Ở 89 trang thì nhanh (p50 ~220ms), nhưng **chục nghìn trang** → index cồng kềnh, chọn trang kém (đúng giới hạn bài SOTA nêu). **Chưa có** sharding/hierarchical index. Eval `scale_probe` cho thấy A1 nở tuyến tính; A2 phẳng khi raw TRÙNG, nhưng nội dung MỚI vẫn tăng số trang.
- ✅ **2026-09-23 — profile thay vì đoán.** `cProfile` trên đường `search` thật (vault 454 trang) chỉ ra 3 khoản KHÔNG ai ngờ, đều là hằng số nhân với N:
  1. `_has_cjk` chạy vòng lặp Python trên TỪNG ký tự của TỪNG token — 2,4 triệu lần gọi/12 câu, ~40% thời gian. Sửa: 1 regex biên dịch sẵn (quét ở tầng C) + kiểm tra CJK **1 lần/chuỗi** thay vì mỗi từ (vault Việt/Anh khỏi soi).
  2. `frontmatter` mặc định dùng `yaml.SafeLoader` THUẦN PYTHON dù libyaml có sẵn → ~25% thời gian là parse lại YAML của 454 trang mỗi câu. Sửa: handler dùng `CSafeLoader`, tự rơi về loader cũ nếu máy không có libyaml.
  3. `iter_wiki_pages` gọi `p.resolve()` (syscall realpath) cho mỗi trang chỉ để loại thư mục `_meta` → 454 syscall/câu. Sửa: so sánh trên đường dẫn tương đối.
- **Kết quả đo lại (A/B cùng tiến trình, cùng câu hỏi):** vault 454 trang p50 **1050 → 719ms**; radar-vault 1.412 trang **2705 → 1766ms**; `sb wiki measure` 1272 → **739ms** (lần đầu đạt target <1000ms). *Chưa động tới thuật toán:* vẫn O(N) — chi phí giờ ~1,25ms/trang, ngoại suy **5k trang ≈ 6s/câu**. Muốn qua mốc đó phải đổi cấu trúc (chỉ mục phân cấp / ANN / sharding theo chủ đề), không phải tối ưu hằng số nữa.

### 7. Multi-hop phụ thuộc LLM
- `answer_multihop` gọi LLM chấm "đủ chưa" MỖI bước → chi phí/độ trễ tăng theo số hop. ✅ Đã vá: `_judge_answerable(..., on_parse_fail=1)` khi multihop → LLM trả rác coi là CHƯA đủ (không dừng sớm sai); WiCER vẫn giữ mặc định 5 (khỏi lặp re-synth). Không có LLM → traverse mù tới hết budget. Chặn bằng Tmax=15/patience=3.
- **Cải thiện (arXiv 2510.18633):** chọn trang frontier theo **bandit** — reward `relevance·(1−max_sim_đã_đọc) + C·√(log/evidence)` (khai thác + phạt trùng + UCB khám phá), 0 LLM (cosine). Tiêu budget khôn hơn FIFO: đọc trang GẦN query trước, tránh trang TRÙNG → phủ nhiều mặt hơn trong cùng Tmax. *Vẫn cần LLM cho sufficiency + tổng hợp cuối.*

### 8. Provenance / hallucination
- LLM vừa **biên dịch** vừa **trả lời** → dù có WiCER (probe→pin fact) + bắt buộc trích `[[nguồn]]` + cờ `⚠️ CHƯA KIỂM CHỨNG`, **không có bảo đảm cứng** mọi câu đều grounded. Trang `status=draft/unverified` vẫn vào retrieval (chỉ gắn cờ).

### 9. Hạ tầng & vận hành
- MCP từng timeout (đã fix JSON-RPC binary readline + protocolVersion). **Single-user**: không khoá ghi → 2 agent sửa cùng trang có thể đua; `log.md` từng **conflict khi git merge** (đã xử lý bằng union). "Agent-native" multi-hop **phụ thuộc client chịu traverse** — client thụ động sẽ không đi nhiều hop. ✅ Giảm nhẹ trên **web**: toggle 🔎 "Đa bước" chạy `answer_multihop` **server-side** (traverse thay client) → client web không cần tự đi hop.

### 10. Bảo mật
- `is_sensitive_note` dùng 3 tầng: (1) path (`secret/`…), (2) frontmatter, (3) ✅ **quét nội dung** (`_has_secret_content`: private key block, API token nhà cung cấp — Google/OpenAI/GitHub/AWS/Slack, hoặc gán `password|api_key|token: <giá-trị ≥12 ký tự>`). Precision-first: 0 oan trên 89 trang vault thật, bắt được note QUÊN gắn nhãn.
- ✅ **2026-07-22: thêm PII số thẻ** (`_has_card_number`): CHỈ báo khi (a) hình dạng thẻ THẬT — 13–19 chữ số liền hoặc nhóm 4-4-4-4, (b) khớp tiền tố Visa/MC/Amex/Discover/JCB/UnionPay, (c) qua **Luhn checksum**, (d) không dính chữ/định-danh (biên `\w`/`.`). Precision-first, **0 oan đo trên vault chính (89) + radar-vault (4283 note)** — đã loại 2 ca oan thật lúc phát triển (DOI Nature trong URL, mảng số 3-số/nhóm). *Chưa phủ:* PII mềm số ĐT/CMND vì dễ oan (không có checksum như thẻ) — vẫn dựa nhãn tay.

---

## Để cân bằng — điểm MẠNH
- **0 hạ tầng nặng** (markdown + SQLite cache, 0 Neo4j/vector-DB) → $0, dễ backup/git.
- **Cost-first, đo được**: eval/measure deterministic 0-LLM, tái lập.
- **Đủ 3 trụ SOTA** (compilability + composability + evolvability) ở quy mô cá nhân.
- **Đa AI**: route task→model (Claude compile / Gemini cheap / Ollama privacy), không khoá 1 nhà.
- **Người vẫn nắm quyền**: dry-run + approval gate; raw bất biến (fallback được).

> **Kết:** hệ mạnh ở *kiến trúc & chi phí*. Đã vá vòng 2026-07-21: embedder EmbeddingGemma (đa ngữ tốt nhất đã đo) · reranker CE opt-in · multihop stop-early · quét secret nội dung · vệ sinh cấu trúc (0 lỗi mở) · **golden 5→23 câu (A2 95.7%)** · **Layer-2 fact-check giảm dương-tính-giả**. Vòng 2026-07-22: **PII số thẻ (Luhn, 0 oan/89+4283 note)** · **`radar merge` gộp chủ đề zero-loss + redirect-invariant 0-link-treo**. Vòng 2026-09-23: **lint phát hiện drift nguồn (0 LLM)** · **`wiki_save` đo độ phủ nguồn** · **`sb eval raw` + truy hồi có provenance (raw hit@1 60→70%, @3 72,5→90%)**. **Yếu còn lại (bản chất, cần người/LLM):** (1) golden vẫn thiên self-test (nay đã ĐO được độ thiên: raw 70% vs golden 95% hit@1) + chưa có baseline RAG MẠNH (LightRAG/HippoRAG) để đo gap thật; (2) fact-check tự động vẫn cần người review (LLM có thể oan/sót); (3) chi phí ingest, provenance, scale O(N), single-user — đánh đổi kiến trúc.
