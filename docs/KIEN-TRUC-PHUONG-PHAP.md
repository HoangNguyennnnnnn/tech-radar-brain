# Kiến trúc & Phương pháp — Second Brain (LLM-Wiki)

> Tài liệu giải thích **từng luồng, từng phương pháp** của dự án đến mức bản chất, kèm phần
> **"hơn các phương pháp hiện tại ở đâu"** cho mỗi kỹ thuật. Diễn giải tiếng Việt, giữ thuật ngữ
> + định danh code tiếng Anh. Số liệu trích từ `docs/eval/` (đo trên dữ liệu thật, 0 LLM ở lõi).

---

## 0. Triết lý nền: "biên dịch MỘT LẦN" thay vì "tra cứu lại mỗi lần"

### Bản chất
RAG cổ điển: mỗi câu hỏi → cắt corpus thô thành chunk → embed → tìm top-k chunk gần nghĩa → nhồi
vào LLM. Kiến thức **không bao giờ được tổ chức lại** — mỗi lần hỏi là mỗi lần đọc lại đống thô.

LLM-Wiki (Karpathy): LLM **biên dịch kiến thức một lần** từ nguồn thô vào **wiki markdown liên kết
chéo** (`vault/_Wiki/`), rồi giữ luôn cập nhật. Người dùng đọc wiki; LLM tóm tắt, liên kết, ghi sổ.
Truy hồi là tìm trên **tri thức đã chưng cất**, không phải trên chunk thô.

Ba lớp bất biến hoá trách nhiệm:

| Lớp | Vị trí | Ai sửa | Tính chất |
|---|---|---|---|
| Raw sources | `00_Inbox/` | người curate; **LLM chỉ đọc** | bất biến — bằng chứng gốc |
| Wiki | `_Wiki/` | **LLM sở hữu hoàn toàn** | tích luỹ, liên kết chéo |
| Schema/meta | `_Wiki/_meta/` | người + LLM co-evolve | index, log, error book |

### Hơn RAG hiện tại ở đâu
- **Chi phí suy luận về gần 0 ở query-time**: việc "hiểu + tổ chức" trả một lần lúc ingest, không
  lặp lại mỗi câu hỏi. RAG trả chi phí đó vô hạn lần.
- **Chống nhiễu bản trùng**: corpus thô lắm bản gần-trùng → RAG lấy top-k toàn bản trùng, đẩy nội
  dung thật ra ngoài. Wiki đã **hợp nhất** trùng lặp lúc ingest. Đo được (`docs/eval/report.md`):
  khi nhồi bản trùng, naive RAG tụt **−20 điểm** recall@1, wiki **phẳng**.
- **Truy nguyên (provenance)**: mọi ý trong wiki đều `[[slug|nhãn]]` về note raw → kiểm chứng được;
  RAG chỉ trả chunk, mất ngữ cảnh nguồn.
- **Đo kiểm chứng trên vault thật**: compiled-wiki (A2) **80%** recall vs naive-RAG (A1) **20%**.

> ⚠️ Đánh đổi: ingest tốn LLM (một lần/nguồn) và wiki có thể lệch nguồn nếu không bảo trì → cần
> WiCER (§2) + Error Book (§3) + lint để giữ trung thực. Đây là lý do các §2–3 tồn tại.

---

## 1. Luồng CAPTURE — nạp nguồn thô (0 LLM)

### Bản chất
`capture.py` + `radar.py` đổ **mọi** nguồn vào một chỗ `00_Inbox/` dưới dạng markdown + frontmatter:
web (`capture url`), commit git, RSS, meeting, file `.docx/.xlsx/.pptx` (stdlib zip+xml) và `.pdf`
(pypdf). `radar crawl` hút RSS/Atom công khai (hợp pháp, $0 — không scrape HTML thẳng), lọc tin
SÁT NGÀY + CHỈ AI/IT, chống lặp bằng ledger `.radar_seen.json` (mỗi link nạp đúng 1 lần).

### Hơn hiện tại ở đâu
- **Một inbox duy nhất, bất biến**: không phân loại sớm (người non-tech không phải quyết "bỏ vào
  thư mục nào") — phân loại là việc của tầng wiki, làm sau bằng LLM.
- **Crawl lịch sự học từ MediaCrawler**: fetch song song có kiểm soát (`--concurrency`),
  retry-backoff, nghỉ ngẫu nhiên giữa các fetch → không bị chặn, không mất tin khi 1 feed lỗi.

---

## 2. Luồng INGEST — biên dịch nguồn → wiki (WiCER, phân rã đa-trang)

### Bản chất
`wiki.ingest()` đọc 1 nguồn raw → LLM **phân rã thành 1 HOẶC NHIỀU trang** liên kết chéo
(`_compile_prompt`): 1 trang concept chính + trang riêng cho mỗi entity/khái niệm con đáng có
(người/sản phẩm/kỹ thuật). Karpathy: *"một nguồn có thể chạm 10–15 trang wiki"*. TÍCH HỢP (không
chép), gắn cờ `> ⚠️ Mâu thuẫn:` nếu trái claim cũ, nối `[[Tên trang]]` ưu tiên 2 chiều, chỉ link
tới trang ĐÃ CÓ (danh sách được nhét vào prompt) hoặc entity tạo trong cùng lần.

**WiCER** (`--verify`, opt-in) — chống mất fact khi biên dịch. Vấn đề đo được (arXiv 2605.07068):
blind-compile **mất 53–60% fact**. Vòng lặp phục hồi (`_synthesize_verified`, ≤2 vòng):
1. `_probe_question` — LLM sinh câu hỏi kiểm tra nhắm 1 fact quan trọng trong nguồn.
2. `_judge_answerable` — chấm 1–5: trang vừa tạo có đủ trả lời probe không?
3. Nếu < 3: `_diagnose_lost` — liệt kê fact bị rơi → **pin** vào prompt → tổng hợp lại.

Kết quả: phục hồi ~80% fact. Ledger hash → idempotent (nguồn không đổi thì không recompile).

### Hơn hiện tại ở đâu
- **Phân rã đa-trang** thay vì "1 nguồn = 1 chunk/1 note": tạo cấu trúc tri thức (graph trang), là
  nền cho PPR (§5) và multi-hop (§6) — thứ RAG chunk-phẳng không có.
- **WiCER = self-verification có mục tiêu**: khác "chain-of-thought" chung chung, nó probe đúng fact
  cụ thể rồi pin lại — vá đúng điểm yếu "mất fact khi nén" của compile.
- **Constraint injection** (từ Error Book, §3) nhét thẳng vào prompt này → LLM **học từ lỗi cũ**.

---

> **Biên dịch ĐỆ QUY (2026-12-02, Recursive Language Models — NeurIPS 2026):** nguồn ≥40 fact → lời gọi 1 LẬP DÀN TRANG (gán mỗi fact cho đúng một trang, fact sót về Anchor), rồi MỖI trang một lời gọi con chỉ thấy fact của nó → không trang nào bị nén chung với cả nguồn (ca lịch sử: paper 65 KB thành 1 trang 4 KB). Dàn trang hỏng → rơi về một lời gọi như cũ.

## 3. Luồng ERROR BOOK — tự sửa lỗi BỀN (evolvability, SOTA arXiv 2605.25480)

### Bản chất
Khác `lint` (phát hiện 1 lần, dry-run), Error Book **giữ sổ lỗi lâu dài** ở
`_meta/.error_book.jsonl` và biến mỗi lỗi LẶP thành **luật ngôn ngữ tự nhiên nhét vào prompt ingest
lần sau** (constraint injection) → LLM ngừng lặp lỗi. Vòng đời:
`discover → attribute → constrain → inject → verify → close`.

Taxonomy 7 loại lỗi, mỗi loại gắn (root_cause, constraint):
`dangling_link · incomplete_page · malformed_ref · unseen_overwrite · index_inconsistency ·
unsupported_fact · cross_page_contradiction`. Ví dụ `dangling_link` → luật *"Chỉ [[link]] tới
trang ĐÃ CÓ hoặc entity đang tạo cùng lần"*. Hai lớp sửa: Layer-1 code (rebuild index, an toàn),
Layer-2 LLM fact-check (opt-in).

### Hơn hiện tại ở đâu
- **Bộ nhớ lỗi xuyên phiên**: hệ RAG/agent thường "quên" lỗi sau mỗi call. Đây là cơ chế để hệ
  **tiến hoá** — càng chạy càng ít lỗi. Ablation bài gốc: **+3.4…4.0 F1**.
- **0 LLM ở lõi** (discover tái dùng lint; constraint là luật tĩnh) → rẻ, chỉ tốn token khi
  chính ingest chạy.

---

> **Luật HỌC được (2026-12-02, MemSkill — NeurIPS 2026):** `sb wiki errorbook --evolve` — designer LLM đọc ca khó (fact bị rơi + lỗi mở), đề xuất luật, chỉ GIỮ luật làm tăng độ phủ fact khi biên dịch lại bộ fact đã lưu (gác cổng + rollback); ingest nạp Top-4 luật hợp nguồn.

## 4. Luồng SEARCH — hybrid nhiều tín hiệu (0 LLM)

### Bản chất (`wiki.search`)
Điểm mỗi trang = tổ hợp:
```
base = 0.5·cosine_norm + 0.5·BM25_norm         # ngữ nghĩa + từ khoá
     + 0.20·title_bonus                         # tỉ lệ từ query khớp TIÊU ĐỀ (tìm đúng "trang tên nó")
     + 0.10·recency                             # prior mới hơn, decay nửa đời 180 ngày (NHẸ)
     + 0.15·PPR                                 # liên tưởng đồ thị [[link]] (§5)
→ nếu SB_RERANKER: re-score top-20 bằng cross-encoder (§7)
```
Chi tiết bản chất:
- **BM25** k1=1.5, b=0.75; tokenizer lọc **stopword tiếng Việt** + giữ Unicode (dấu VN, CJK) →
  chính xác cho query tiếng Việt, và **bigram CJK** cho tiếng Nhật (không dấu cách).
- **cosine** qua EmbeddingGemma-300M (onnxruntime, đa ngữ 768 chiều — §embedder), tính bằng
  **numpy matmul chuẩn hoá 1 lần** (§13) → nhanh 35× so với vòng Python.
- **Guard 0-khớp-chữ**: trang có BM25=cosine=0 bị loại → recency/PPR/title **không** kéo trang lạc
  đề lên. Đây là chốt precision quan trọng.
- Loại trang `archived`/`superseded` (temporal hygiene). Offline/lỗi embedding → **fallback
  BM25-only**, không sập.

### Hơn hiện tại ở đâu
- **Fusion đã kiểm chứng THẮNG RRF** trên 2 bộ công khai (`docs/eval/bench-public.md`): HotpotQA
  hybrid 77% recall@5 vs RRF 74%; XQuAD-vi MRR 0.973 — giữ công thức là quyết định **bằng số**, không
  theo mốt.
- **Title-boost + recency prior**: hai tín hiệu RAG thuần cosine bỏ lỡ — "tìm đúng trang mang tên
  khái niệm" và "ưu tiên bản mới" — nhưng được chặn để **không lấn relevance** (trang cũ đúng hơn
  vẫn thắng trang mới hơi liên quan; có test).

---

## 5. Luồng PPR — trí nhớ LIÊN TƯỞNG trên đồ thị [[link]] (HippoRAG-2 style)

### Bản chất (`_assoc_graph` + `_ppr`)
Wiki tự bảo trì một **đồ thị [[link]] 2 chiều** giữa các trang (alias được resolve, chỉ giữ cạnh
wiki↔wiki). Khi search: lấy top-8 hit làm **seed**, chạy **Personalized PageRank** (power iteration,
α=0.15) trên đồ thị đó → trang nào được các hit đầu **trỏ tới nhiều** sẽ nổi lên, cộng vào `base`
với trọng số 0.15. Ví dụ: trang "Bản đồ — RAG" link thẳng tới đích → được kéo lên dù không khớp
chữ trực tiếp.

### Hơn hiện tại ở đâu
- **Liên tưởng nhiều bước không cần LLM**: bắt được quan hệ "A liên quan B vì cùng được C trỏ tới" —
  đúng tinh thần HippoRAG-2 (hippocampal indexing), nhưng chạy tức thời ở quy mô cá nhân, tái dùng
  đồ thị `[[link]]` **đã có sẵn** (không phải xây knowledge graph riêng như GraphRAG/Neo4j).
- **Đo A/B không thụt lùi**: golden recall@8 80.0% = 80.0% (bật/tắt PPR) — thêm tín hiệu mà không
  hại, nhắm ca câu bản-đồ/đa-hop. Guard 0-khớp-chữ giữ nó khỏi kéo trang lạc đề.

---

## 6. Luồng MULTI-HOP — compositional retrieval + BANDIT (SOTA arXiv 2510.18633)

### Bản chất (`answer_multihop` → `_traverse` → `_bandit_pick`)
Câu đa-hop (A→B→đáp án) cần **đi qua nhiều trang**, không phải top-k một phát. Cơ chế:
1. **Chọn chiến lược**: câu có thực thể → *search-first*; câu mở → *browse-first* (đọc `index.md`
   trước để lấy bản đồ).
2. **Seed frontier** bằng `search` (giữ thứ hạng title-boost).
3. Mỗi bước chọn trang tiếp theo bằng **bandit** — reward:
   ```
   reward = relevance − 0.25·max_sim_đã_đọc + 0.1·UCB_khám_phá
   relevance = max(cosine(query,trang), seed_boost)      # giữ tín hiệu search mạnh
   UCB = √(log(steps)/(1+số_trang_trỏ_tới))              # trang nhiều "bằng chứng" được thử
   ```
4. Đọc trang → gộp bằng chứng → **đi theo [[link]] RA** (bridge sang hop kế) → nhồi frontier.
5. **Sufficiency**: LLM chấm "đủ trả lời chưa?" (`_judge_answerable` ≥ 4) → dừng sớm.
6. Dừng khi: đủ / hết budget `Tmax=15` / `patience=3` bước không thêm link mới.

### Hơn hiện tại ở đâu
- **Bandit tiêu budget khôn hơn FIFO**: cân bằng KHAI THÁC (relevance) ↔ KHÁM PHÁ (UCB) ↔ PHẠT
  TRÙNG (diversity). Đo A/B (`docs/eval/multihop-report.md`): bandit ≥ FIFO, **độ trùng trang đọc
  thấp hơn** (0.572 < 0.582), recall/rank không thua.
- **Bài học tinh chỉnh từ eval**: phạt trùng dạng NHÂN của bài gốc quá mạnh cho wiki (2 trang liên
  quan như GraphRAG↔Knowledge Graph cosine cao nhưng CẢ HAI đúng → mất −25pp recall) → đổi sang
  **phạt TRỪ NHẸ** (W=0.25). Đây là điều chỉnh vượt bài gốc, có số hậu thuẫn.
- **Thoái lui an toàn**: thiếu embedding → rơi về FIFO; LLM lỗi ở sufficiency → cứ traverse tiếp,
  không sập.
- **Đã lên web**: bật bằng **toggle 🔎 "Đa bước"** ở tab Trò chuyện (`answer_multihop` nhận thêm
  `history` → hiểu câu tiếp nối trong hội thoại; trả `steps`/`strategy` cho UI). Trước đây chỉ
  `sb wiki ask --multihop` / MCP `wiki_read`.

---

## 7. Luồng RERANKER — cross-encoder re-score (opt-in, mới nhất)

### Bản chất (`embeddings.rerank` + hook trong `search`)
Bi-encoder (cosine) embed query và doc **riêng lẻ** rồi so — nhanh nhưng bỏ sót liên quan gián tiếp.
Cross-encoder (`Xenova/ms-marco-MiniLM-L-6-v2`, 22M) đọc **CẢ query lẫn doc trong một lượt** → chính
xác hơn hẳn, nhưng phải chấm từng cặp nên chỉ dùng **re-score cửa sổ top-20** của hybrid rồi xếp
lại trong cửa sổ đó. Bật bằng env `SB_RERANKER=1` (toàn cục, CLI/MCP) **hoặc** tham số `rerank=True`
truyền từ web — **toggle 🎯 "Chính xác cao"** ở tab Trò chuyện (thread `search`→`query_context`→
`answer` và cả `_traverse` khi kèm Đa bước). Mặc định TẮT; lỗi/offline → giữ nguyên thứ tự hybrid.

### Hơn hiện tại ở đâu & số đo
- **Đòn bẩy chất lượng lớn nhất còn lại** cho đa-hop tiếng Anh (`docs/eval/bench-rerank-hotpot.md`):
  HotpotQA hybrid **81→91% hit@1**, **77→83.2% recall@5**, MRR 0.884→0.944 — chạm đẳng SOTA (các hệ
  top thường cần cross-encoder + GPU) **trên CPU, 0 vector DB**.
- **Đánh đổi trung thực đã đo**: +2–4s/câu trên CPU (chấm 20 cặp văn dài), và CE MiniLM thiên tiếng
  Anh → Việt/Nhật đã bão hoà (97–100% recall@5) nên KHÔNG bật mặc định. Golden vault thật:
  80%=80% (không hại). → để **opt-in**, đúng nguyên tắc "phần cứng nào, cấu hình nấy".

---

## 8. Luồng AUTO-WIKILINK — cascade PRECISION-FIRST (0 LLM → opt-in LLM)

### Bản chất (`wikilink.py`, cascade "rẻ trước, đắt sau")
- **T0 (0 LLM)**: Aho-Corasick khớp title + `aliases` (đa ngữ VN/JP/EN). Mask code/frontmatter/link
  sẵn có **giữ nguyên offset**; boundary check theo `\p{L}` (Latin cạnh CJK/kana VẪN nối 'GPTは'
  nhưng 'GPTX' không; full-width ＧＰＴ↔GPT gập 1:1 giữ offset); CJK longest-match; first-occurrence.
  → 1 candidate: auto-link. ≥2 candidate (mention nhập nhằng): chuyển T1.
- **T1 (0 API)**: margin rule — cosine ngữ cảnh quanh mention vs profile embedding từng candidate.
  top1≥TAU_AUTO(0.82) & margin(top1−top2)≥DELTA(0.03) → link; ≥TAU_FLOOR(0.60) → **gray** (đẩy
  `link-review.md` chờ duyệt); dưới → bỏ.
- **Semantic gate** (`gate=`, dùng cho radar): cổng ngữ nghĩa BẮT BUỘC mọi link — cosine(ngữ cảnh ↔
  trang đích) ≥ ngưỡng mới nối. Hiệu chỉnh trên phân bố thật 530 ứng viên (median 0.44, p75 0.52) →
  chọn **0.50**. Offline → KHÔNG link (precision-first).

### Hơn hiện tại ở đâu
- **Precision-first có kiểm soát chi phí**: đa số link giải quyết ở T0 (miễn phí); chỉ mention nhập
  nhằng mới tốn cosine; T2 (LLM/GLiNER) là hướng mở rộng chưa hiện thực. Khác các auto-linker string-match thuần (nối bừa
  alias đa nghĩa) — ở đây **gate ngữ nghĩa chặn** ("radar" → trang nào?).
- **Đa ngữ thật đến ký tự**: xử lý đúng ranh giới Latin↔kana↔CJK, full-width, katakana — chỗ hầu hết
  tokenizer Latin-centric sai.

---

## 9. Luồng RADAR — tin công nghệ 2 lớp, tích hợp zero-loss

### Bản chất (`radar.synthesize_notes`)
`crawl` (0 LLM) → `enrich` (bù nội dung tin ngắn) → `notes` (Gemini gom): mỗi chủ đề thành **2 lớp**:
- `Radar — X` (TÓM TẮT: chắt lọc Điểm chính) ↔ `Radar — X (chi tiết)` (KHO tích luỹ đầy đủ).
- **Chủ đề ổn định định danh**: chủ đề tái xuất → cosine khớp về note cũ (`_match_existing_topic`) →
  chống phình/trùng.
- **Tích hợp zero-loss** (`_integrate_detail`): khi cập nhật, LLM GỘP mới vào cũ; **guard WiCER-lite**
  — nếu bản gộp ngắn bất thường (< 0.9× bản cũ = dấu hiệu rơi fact) → giữ NGUYÊN cũ + nối phần mới
  (union) → **không mất fact**. **Cổng số liệu** (0 LLM, 2026-11-30): bản gộp có số đo không có ở
  cũ ∪ mới, hoặc làm rơi số đo của bản cũ → cũng union. Lý do: "Useful Memories Become Faulty When
  Continuously Updated by LLMs" (arXiv 2605.12978, NeurIPS 2026) — bộ nhớ LLM gộp đi gộp lại tụt
  dần, chữa bằng giữ bản gốc + chặn gộp khi không chắc. Đo lịch sử 60 đêm / 675 lần detail đổi:
  cổng chỉ chặn 1 lần → bảo hiểm gần như 0 chi phí, không làm trang phình.
- **Decay**: `Bảng tin nổi cộm` giảm theo tuổi tin; chủ đề nguội > 60 ngày → archived.
- **TỪ KHOÁ → aliases** (frontmatter, merge giữ cũ) → nền cho cascade wikilink (§8).

### Hơn hiện tại ở đâu
- **2 lớp tóm tắt↔chi tiết**: đọc nhanh mà vẫn giữ kho đầy đủ — khác feed reader (chỉ list) hay
  RAG (chỉ chunk).
- **Zero-loss có guard định lượng**: đa số hệ "tóm tắt lại" ghi đè mất thông tin cũ; ở đây có chốt
  độ dài chống rơi fact.

---

## 10. Luồng RELINK — provenance tại NGUỒN (fix mới nhất)

### Bản chất (`_relink_inline_sources` + `relink_pages`)
Vấn đề gốc: LLM khi gom tin **tự bịa** link tham chiếu trong body — `[[Tin 28]]` (số thứ tự digest),
`[[arXiv:2606.xxx]]` (ID thấy trong tin) — không phải trang wiki nào → lint báo broken, và **mỗi
nightly regenerate lại tái tạo** (vá tay vô ích). Fix deterministic 0-LLM:
- `[[Tin N]]` → file note raw thứ N trong digest (còn ngữ cảnh batch khi sinh).
- `[[arXiv:ID]]` → note raw chứa ID trong title/summary/source.
- Không map được → **bỏ link** (giữ chữ, hết dangling).
Chạy NGAY khi `synthesize_notes` sinh + `relink_pages` dọn trang cũ cuối mỗi lần notes.

### Hơn hiện tại ở đâu & số đo
- **Sửa tại nguồn thay vì vá triệu chứng**: nightly hết đẻ ra link gãy. Đo radar-vault: broken
  **17 → 0**. Provenance (mọi ý truy về note raw thật) là điểm nhiều RAG thương mại còn yếu.

---

## 11. Luồng MEMORY EVOLUTION — add/update/supersede (A-MEM/Mem0)

### Bản chất (MCP `wiki_save`/`wiki_update`/`wiki_supersede`)
- `wiki_save` trả `decision` (add/update/noop) + `auto_linked` (tự nối 2 chiều trang giống nhau).
- Khái niệm đã có trang → `wiki_update` (**BỔ SUNG**, không ghi đè; `contradicts=` gắn cờ ⚠️).
- Claim cũ SAI → `wiki_supersede` đưa claim cũ vào `## Đã thay thế (lịch sử)` (không xoá).
- Cả hai trả `review_neighbors` (trang trỏ tới trang vừa đổi) → **cập nhật bộ nhớ lan toả**.

### Hơn hiện tại ở đâu
- **Bộ nhớ tiến hoá, không phá huỷ**: cập nhật là bổ sung/thay-thế-có-lịch-sử, giữ được "vì sao
  từng tin điều X" — khác memory ghi đè phẳng của chatbot.
- **Lan toả (propagation)**: đổi 1 trang → nhắc rà trang láng giềng, giống cơ chế củng cố trí nhớ.

---

## 12. Luồng MULTI-AI ROUTING — đúng model cho đúng việc

### Bản chất (`llm.complete(task=...)` → `Settings.model_for`)
Không khoá 1 model. Route theo việc:
- `task="compile"` (suy luận nặng: ingest/persona/answer/verify) → nên Claude.
- `task="cheap"` (batch rẻ: radar gom tin/tích hợp) → nên Gemini Flash.
- `task="privacy"` (note nhạy cảm/offline) → Ollama local.
- Mọi task qua **fallback chain** (`SB_LLM_FALLBACK`) + litellm `num_retries=3` backoff → 429/503
  không làm rớt.

### Hơn hiện tại ở đâu
- **Cost-first + privacy-first có cấu trúc**: việc rẻ không đốt token model đắt; note nhạy cảm không
  rời máy. MCP server là mặt phẳng đa-client (Claude Code / Cursor / Antigravity cùng đọc-ghi 1 vault).

---

## 13. Luồng EVAL — chứng minh bằng SỐ, và tăng tốc

### Bản chất (`eval.py`)
- **Recall đường production** (`eval qa`): recall@k k∈{1,3,5,8} của `query_context` (đúng hàm
  answer/MCP/web gọi) trên golden set, 0 LLM, chạy trên BẢN SAO vault (đường đọc ghi `log.md`). Đo
  thẳng `search()` từng che lỗi index-first (search 100% nhưng `query_context` 50% @5).
- **RAGAS native** (`eval ragas`, `ragas_eval.py`): chấm câu trả lời — faithfulness (N/A khi từ chối),
  answer relevancy (cosine; đọc theo TRẦN đo được ~0.92, không so 1.0), context precision/recall.
- *Lịch sử:* A1 naive-RAG vs A2 compiled-wiki (95.7% vs 34.8% recall@8, kể cả naive+hybrid+reranker;
  quy mô ×N A1 nở tuyến tính; nhiễu bản-trùng A1 −20pp) — đã chứng minh xong, code gỡ 2026-09-18.
- **Benchmark công khai** (`eval bench`): HotpotQA (đa-hop EN) + XQuAD-vi + JSQuAD-ja, ablation
  5–6 arm (dense/bm25/hybrid/rrf/rrf+title[/+rerank]) — **cùng stack** với `wiki.search`.
- **Tăng tốc scoring numpy**: cosine → matmul chuẩn hoá 1 lần; BM25 → `_bm25_prep` tính 1 lần/corpus
  (thay vì đếm lại mỗi query). Micro-bench: **58.6s → 1.7s = 35×**, **parity** (5 arm ra đúng số cũ,
  top-5 khớp) → "nhanh mà KHÔNG sai".

### Hơn hiện tại ở đâu
- **Tự đo trên chính stack prod** (không phải leaderboard rời): mọi quyết định kiến trúc (giữ
  fusion, thêm PPR, giữ mpnet, bật/tắt reranker) đều có A/B đứng sau. Đây là kỷ luật "đo trước, tin
  sau" — hiếm ở PKM cá nhân.

---

## 14. Hạ tầng EMBEDDINGS — cache ghim + registry model tuỳ biến

### Bản chất (`embeddings.py`)
- **Cache model GHIM** vào repo `.fastembed_cache/` (KHÔNG để rơi về `%TEMP%` — Windows dọn temp
  xoá `model.onnx` → cả tầng ngữ nghĩa **degrade âm thầm** vì mọi caller đều except-pass).
- **`embed_cached`**: cache vector theo hash nội dung (khoá gồm cả tên model → đổi model tự miss,
  không tái dùng vector sai chiều) → chỉ embed text mới/đổi, tránh O(n²).
- **Embedder mặc định EmbeddingGemma-300M** (int8 ONNX, chạy thẳng onnxruntime): A/B thật
  (`docs/eval/bench-embeddinggemma.md`) thắng rõ mpnet+Qwen3 cả EN lẫn JA (dense EN 74.5→91.0,
  JA 51.5→75.5 hit@1), chỉ chậm ~20% lúc embed 1-lần. Opt-in đổi qua `SB_EMBEDDING_MODEL`: mpnet
  (nhanh hơn ~20%) · Qwen3-0.6B (đa-hop EN mạnh nhưng CPU 3.5× chậm, `bench-qwen3.md`).

### Hơn hiện tại ở đâu
- **Phòng lỗi im lặng**: bug "cache bị Windows xoá → ngữ nghĩa chết mà không ai biết" là loại lỗi
  nguy hiểm nhất; ghim cache + hash-key model là hàng rào chủ động.

---

## 15. Bức tranh tổng — vì sao tổ hợp này "hơn"

| Chiều | RAG cổ điển | GraphRAG/Neo4j | **Dự án này (LLM-Wiki)** |
|---|---|---|---|
| Tổ chức tri thức | chunk phẳng | graph riêng, nặng | **wiki markdown + [[link]] (nhẹ, đọc được)** |
| Chi phí query | LLM mỗi lần | LLM + graph query | **0 LLM để search; LLM chỉ khi cần tổng hợp** |
| Hạ tầng | vector DB | Neo4j + vector DB | **0 vector DB, 0 Neo4j — file + index.md** |
| Đa-hop | kém | tốt (đắt) | **traverse [[link]] + bandit (rẻ, có số)** |
| Chống mất fact | — | — | **WiCER + Error Book (tiến hoá)** |
| Chống nhiễu trùng | tụt −20pp | — | **phẳng (hợp nhất lúc ingest)** |
| Provenance | chunk rời | node | **[[slug]] về raw, truy nguyên từng ý** |
| Chạy trên CPU | có | khó | **có — 91% hit@1 với reranker, 0 GPU** |

**Luận điểm cốt lõi**: dự án không phát minh 1 thuật toán mới, mà **tổ hợp đúng** các pattern SOTA
2026 (LLM-Wiki compile-once · WiCER · Error Book evolvability · HippoRAG-2 PPR · bandit multi-hop ·
cross-encoder rerank) trên một nền **nhẹ, offline-first, cost-first, đo-được** — và mỗi lựa chọn đều
có A/B đứng sau, kể cả những hướng đã **loại bằng số** (RRF thua fusion; Qwen3 chậm; model to nổ RAM).

---

## Bản đồ code → phương pháp

| Phương pháp | File | Hàm/điểm chính |
|---|---|---|
| Ingest + WiCER | `wiki/ingestion.py` | `ingest`, `_compile_prompt`, `_synthesize_verified` |
| Error Book | `errorbook.py` | `_RULES`, discover/constrain/inject/verify |
| Hybrid search | `wiki/retrieval.py` | `search`, `query_context` (đường production) |
| PPR | `wiki/retrieval.py` | `_assoc_graph`, `_ppr` |
| Multi-hop + bandit | `wiki/multihop.py` | `answer_multihop`, `_traverse`, `_bandit_pick` |
| Reranker | `embeddings.py`, `wiki/retrieval.py` | `rerank`, hook `SB_RERANKER` trong `search` |
| Cascade wikilink | `wikilink.py` | T0 Aho-Corasick, T1 margin, `gate` |
| Radar 2 lớp | `radar/pipeline.py`, `radar/notes.py` | `synthesize_notes`, `_integrate_detail` |
| Relink provenance | `radar/links.py` | `_relink_inline_sources`, `relink_pages` |
| Multi-AI routing | `llm.py`, `config.py` | `complete(task=)`, `model_for` |
| Eval + speedup | `eval.py`, `ragas_eval.py` | `retrieval_report`, `bench_public`, RAGAS `evaluate`; BM25 dùng chung `wiki/text.py` |
| Embeddings hạ tầng | `embeddings.py` | cache ghim, `embed_cached`, custom registry |

> Số liệu chi tiết: `docs/eval/{report,bench-public,bench-rerank-hotpot,bench-qwen3,multihop-report}.md`.
