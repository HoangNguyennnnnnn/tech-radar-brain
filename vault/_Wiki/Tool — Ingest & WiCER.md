---
type: guide
aliases:
- Ingest
- verify-refine ingest
- Wiki Compile-Edit-Refine
- chống mất fact
source_count: 0
sources: []
status: evergreen
summary: Biên dịch 1 nguồn thô → nhiều trang wiki; WiCER = vòng probe→chấm→pin fact
  mất→tổng hợp lại để chống rơi dữ kiện khi nén.
tags:
- type/guide
- domain/dev
updated: '2026-12-06'
---

# Tool — Ingest & WiCER

> Một phần của [[Bản đồ — Kiến trúc kỹ thuật]]. File: `wiki.py` → `ingest()`, `_synthesize_verified()`.
> Trang này giải thích **đến bản chất**: vì sao nén văn bản làm rơi fact, WiCER vá thế nào, tham số vì
> sao đặt vậy, giới hạn ở đâu, và nguồn gốc THẬT (paper WiCER 2605.07068 + cảm hứng CEGAR — đã ingest).

## 1. Ingest làm gì (khung ngoài)

Biên dịch **1 [[Raw sources|nguồn thô]] → NHIỀU trang wiki** liên kết chéo (đúng tinh thần [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]:
"một nguồn có thể chạm 10–15 trang"). Bốn bước trong `ingest()`:

1. **Idempotency** — `_src_hash()` (SHA1 của body nguồn) so với `.ingest_ledger.json`. Trùng hash → `skipped`
   (không tốn LLM). `--force` bỏ qua. → cùng một nguồn không bị biên dịch lại vô ích.
2. **Phân rã** — `_compile_prompt()` yêu cầu LLM tách **1 trang concept chính + các trang entity con**, và chỉ
   được gắn liên kết `wikilink` tới trang trong `existing_titles` (chống link treo). LLM trả các khối `=== PAGE: <tên> ===`;
   `_parse_pages()` tách (không tách được → gộp về 1 trang fallback).
3. **Ghi (Memory Evolution)** — `_write_pages_evolving()`: trang chưa có → ADD; nguồn này đã từng tạo trang đó →
   ghi đè bản của chính nó; trang có sẵn từ nguồn KHÁC → MERGE (tích luỹ, không mất fact cũ); xong → `evolve_neighbors`
   (tự nối trang giống nhau). Chi tiết: [[Tool — Memory Evolution (tổng quan)]].
4. **Ghi sổ** — `rebuild_index()` + `log_event("ingest", …)` + cập nhật ledger hash.

## 2. Vấn đề cốt lõi: nén văn bản là quá trình LÀM MẤT thông tin

Biên dịch = yêu cầu LLM đọc một văn bản dài rồi **viết lại ngắn hơn**. Đây là **nén có mất mát (lossy)**. LLM
quyết định "ý nào đáng giữ" theo mức độ nổi bật *bề mặt* — nên hay đánh rơi đúng những thứ ta cần:

- **Số liệu cụ thể** (đo được: "tăng 3.4 [[F1 Score|điểm F1]]", "nửa đời 180 ngày") → bị làm mờ thành "cải thiện đáng kể".
- **Quan hệ/điều kiện** ("A chỉ đúng khi B") → rút thành "A đúng", mất mệnh đề điều kiện.
- **Tên riêng, ngày tháng, ngoại lệ** → coi là chi tiết phụ, lược đi.

Đây không phải lỗi ngẫu nhiên mà là **thiên lệch hệ thống của nén**: cùng một prompt "tóm tắt" sẽ rơi cùng loại
fact. Đo trong dự án: **blind-compile (nén một phát, không kiểm) mất 53–60% fact quan trọng**. Với một "bộ não"
mà mục đích là *tra lại được về sau*, mất fact = mất chính giá trị của nó. Đó là lý do WiCER tồn tại.

## 3. WiCER — vòng lặp tự kiểm có MỤC TIÊU (`--verify`, opt-in)

WiCER = **Wiki Compile → Examine → Refine**. Ý tưởng: sau khi nén xong, **tự đặt một câu hỏi kiểm tra** nhắm
đúng một fact quan trọng; nếu trang không trả lời được → tức là đã rơi fact → **ép giữ nó rồi biên dịch lại**.

### 3.1. Thuật toán (đúng như `_synthesize_verified`, `wiki.py`)

```
pinned = []                                   # danh sách fact BẮT BUỘC giữ
pages  = _synthesize(src, existing, pinned)   # vòng nén đầu tiên (pinned rỗng)
probe  = _probe_question(src)                 # 1 câu hỏi nhắm 1 fact quan trọng trong NGUỒN
lặp tối đa 2 vòng:
    combined = nối body mọi trang vừa tạo
    score    = _judge_answerable(combined, probe)   # chấm 1..5
    nếu score >= 3:  dừng                            # trang đã đủ trả lời probe
    lost = _diagnose_lost(src, combined, probe)      # fact NÀO có ở nguồn mà thiếu ở trang (≤3)
    nếu lost rỗng: dừng                               # không chỉ ra được gì thêm → thôi
    pinned += lost                                    # ghim fact bị mất
    pages = _synthesize(src, existing, pinned)        # BIÊN DỊCH LẠI, lần này có pinned
trả (pages, {probe, iters, pinned, scores})
```

### 3.2. Ba lời gọi LLM con — mỗi cái làm gì (và vì sao dùng model RẺ)

| Hàm | Prompt (bản chất) | Trả về | Vì sao |
|---|---|---|---|
| `_probe_question(src)` | "Sinh 1 câu hỏi NGẮN nhắm MỘT fact quan trọng/cụ thể trong nguồn (số liệu/tên/quan hệ/kết luận)" | 1 câu hỏi | Kiểm 1 fact *quan trọng* thay vì kiểm chung chung → phát hiện đúng loại mất mát nguy hiểm |
| `_judge_answerable(page, q)` | "Chấm 1–5: trang này có ĐỦ thông tin trả lời câu hỏi không?" | 1 chữ số | Biến "đủ/thiếu" thành tín hiệu số để quyết định dừng/lặp |
| `_diagnose_lost(src, page, q)` | "Fact nào CÓ ở nguồn nhưng VẮNG ở trang? Liệt kê ≤3, mỗi dòng '- '" | ≤3 dòng fact | Chỉ ĐÍCH DANH fact rơi → biết cái gì để ghim |

Cả ba chạy `task="cheap"` (model rẻ/nhanh, vd Gemini Flash) vì đây là việc **phán đoán ngắn**, không phải suy
luận nặng — dồn ngân sách token cho vòng `_synthesize` (biên dịch) mới đáng.

### 3.3. Cơ chế "pin" — vì sao ghim lại hiệu quả

`pinned` được **nhét thẳng vào prompt biên dịch** ở vòng sau (`_synthesize(src, existing, pinned, …)` chuyển
`pinned` thành các dòng ràng buộc kiểu *"BẮT BUỘC giữ các fact sau: …"*). Nghĩa là ta **không sửa tay trang**,
mà **thay đổi đề bài** để lần nén sau không rơi đúng fact đó nữa. Đây chính là *[[Tool — Error Book (tự sửa lỗi)|constraint injection]]* — cùng cơ
chế mà Error Book dùng để chống lỗi lặp (xem §6).

## 4. Ví dụ chạy (minh hoạ)

Nguồn: một bài về "[[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]]" có câu *"int8 cắt vector 768→256 ([[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]]) gần như không mất chất, chỉ chậm ~20% lúc embed"*.

1. Vòng 1 nén ra trang, nhưng LLM rút gọn thành "Gemma nhanh và đa ngữ" — **rơi con số 20% và cơ chế [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]]**.
2. `probe` = *"[[Thuật toán — Embeddings (EmbeddingGemma)|EmbeddingGemma]] đánh đổi tốc độ bao nhiêu để đạt chất lượng, bằng cách nào?"*
3. `judge(trang, probe)` = **2** (trang không có con số/cơ chế) → < 3 → tiếp.
4. `diagnose` = `["chậm ~20% khi embed tài liệu", "Matryoshka cắt 768→256 gần như không mất chất"]`.
5. `pinned` nhận 2 fact đó → **biên dịch lại**; trang mới giữ đúng 2 dữ kiện.
6. `judge` lần 2 = **4** ≥ 3 → dừng. `iters=1, pinned=2`.

## 5. Vì sao các tham số đặt vậy (quyết định thiết kế)

- **Ngưỡng dừng `score ≥ 3`** (trên thang 1–5): "đủ dùng", không đòi hoàn hảo (5). Đòi 5 sẽ lặp vô ích vì
  judge là LLM có nhiễu; 3 cân bằng phục hồi-fact ↔ chi phí.
- **`max_iter = 2`**: đo cho thấy phần lớn fact được cứu ở vòng 1; vòng 2 vét nốt; quá 2 thì lợi ích giảm dần
  mà token tăng tuyến tính → chốt 2.
- **`on_parse_fail = 5` trong judge**: nếu LLM trả rác (không có chữ số), coi như **đã đủ** (5) → *dừng*.
  Chủ ý: WiCER thà **bỏ lỡ một lần vá** còn hơn **lặp vô hạn** khi judge hỏng. (Ngược lại, [[Thuật toán — Multi-hop & Bandit|multi-hop]] truyền
  `on_parse_fail=1` để KHÔNG dừng traverse sớm — cùng hàm, hai chế độ, xem [[Tool — Truy hồi (Search, Query, Ask)]].)
- **`_diagnose_lost` trả rỗng → dừng**: nếu không chỉ ra được fact nào thiếu thì lặp thêm cũng vô nghĩa.
- **Chỉ probe MỘT fact/lần**: rẻ và nhắm trúng "fact nổi bật dễ bị bỏ"; không cố phủ mọi fact (sẽ đắt). Đây là
  đánh đổi *recall thấp hơn nhưng precision cao* của việc kiểm.

## 6. Quan hệ với các cơ chế khác trong hệ

- **Error Book** (`errorbook.py`) dùng **cùng cơ chế pin** nhưng cho *lỗi cấu trúc lặp lại* (link treo, mâu
  thuẫn…): biến lỗi thành **luật** nhét vào prompt ingest → LLM ngừng lặp lỗi. WiCER lo *nội dung bị rơi*;
  Error Book lo *lỗi hình thức lặp*. (Chưa có trang riêng — sẽ bổ sung.)
- **`--verify` là opt-in** vì tốn thêm token (3 lời gọi cheap + tối đa 1–2 lần biên dịch lại). Mặc định TẮT;
  bật khi nguồn quan trọng/nhiều số liệu.

## 7. Giới hạn trung thực (đọc kỹ chỗ này)

- **Chỉ kiểm 1 fact/probe** → fact quan trọng thứ hai vẫn có thể rơi mà không bị bắt. WiCER *giảm* mất mát,
  không *triệt tiêu*.
- **Judge và diagnose đều là LLM** → có thể chấm sai (báo "đủ" khi thực ra thiếu). `on_parse_fail=5` càng
  nghiêng về "dừng sớm". Đây là đánh đổi có chủ đích (an toàn khỏi vòng lặp), không phải bug.
- **Phục hồi ~80% fact** (theo đo nội bộ) — nghĩa là ~20% vẫn mất. Không phải "không mất fact", mà "mất ít hơn hẳn".

## 8. Nguồn gốc (paper THẬT — đã đọc & ingest)

WiCER dựa trên một **paper có thật**, đã tải về `00_Inbox` và ingest vào vault:

- **WiCER: Wiki-memory Compile, Evaluate, Refine** — Juan M. Huerta (Zinnia Tech Solutions), arXiv **2605.07068**.
  Trang khái niệm đầy đủ từ ingest: [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]. Xác nhận đúng số liệu:
  blind-compile **53–60% catastrophic failure**, 1–2 vòng phục hồi **80%**, giảm **55%** lỗi thảm khốc.
- **Cảm hứng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] = CEGAR** (Counterexample-Guided Abstraction Refinement) — không phải Chain-of-Verification
  như bản nháp trước đoán. Xem [[CEGAR (Counterexample-Guided Abstraction Refinement)]].
- **Phát hiện then chốt của paper:** lợi ích đến từ **chẩn đoán CÓ MỤC TIÊU** (+0.95 điểm), **không** phải ghim
  chung chung (+0.16) → xác nhận thiết kế `_diagnose_lost` (chỉ đích danh fact rơi) quan trọng hơn việc pin thô.
- Họ ý tưởng liên quan (self-verify): Chain-of-Verification (Dhuliawala et al., [[arXiv-2309.11495|2309.11495]]), Self-Refine
  (Madaan et al., 2303.17651) — [[Sentence-BERT]], [[Lost in the Middle Problem]] cũng do paper trích dẫn.

> **Sửa lỗi minh bạch:** bản nháp trước của trang này gọi `2605.07068` là "future-dated, không truy được" và đoán
> lineage là CoVe — **cả hai đều SAI**: paper CÓ THẬT trên arXiv (trong dòng thời gian của môi trường này), đã
> ingest, và cảm hứng thật là CEGAR. Đã sửa sau khi đọc paper gốc.

## 8b. Hướng kế thừa & phương pháp thay thế (đã ingest)

Không hướng nào "hơn tuyệt đối" — WiCER mạnh ở **training-free, rẻ (~$1–2/lần), 0 đổi kiến trúc model**. Ba hướng
đánh đổi tính đơn giản đó để mạnh hơn ở chiều khác (đã tải paper + ingest):

| Hướng | Ý tưởng cốt lõi | Hơn WiCER ở | Đánh đổi |
|---|---|---|---|
| [[Online WiCER]] ([[Streaming Knowledge Compilation]]) | Ghim **chủ động** theo [[Materiality Signal (ϕt)\|materiality signal ϕt]] TRƯỚC khi query lỗi; incremental compile + full recompile định kỳ; regret bound O(√(T·log K)) | **corpus cập nhật liên tục** (news/wiki/y tế) | phức tạp hơn, cần scorer dự đoán |
| [[Latent Context Compilation]] | Nén context thành **[[Buffer Tokens]] (latent)** qua LoRA tạm (bỏ sau compile) | nén **16–32×** (WiCER ~50%), không cần probe | cần GPU train LoRA mỗi corpus (không training-free) |
| [[LCLM (Latent Context Language Models)\|LCLM]] | Train hẳn encoder 0.6B + decoder 4B chuyên nén context | TTFT nhanh **5–8×**, tương thích [[vLLM]]/[[SGLang]] | là *general* compression, KHÔNG phải knowledge-compilation; phải train model |

> **Liên quan TRỰC TIẾP dự án:** [[Online WiCER]] giải đúng **điểm yếu corpus-tĩnh của WiCER** — mà dự án lại CÓ
> corpus streaming ([[Bản đồ — Vòng đời tri thức (trùng, nhiễu, cũ, cập nhật, tách)|radar-vault crawl tin hằng ngày]]).
> **Materiality-scored pinning** (ghim chủ động fact quan trọng thay vì recompile mù) là hướng nâng cấp tự nhiên cho
> radar. Đây là ví dụ "bộ não tự học SOTA mới về chính mình" — 4 paper WiCER-family đã nằm trong vault, liên kết chéo.

## 9. Trả về & cách dùng

- Trả: `{action, page (trang chính), pages[] (mọi trang + decision/auto_linked), source, verify?}`;
  `verify` = `{probe, iters, pinned, scores}`.
- CLI: `sb wiki ingest <note> [--verify]`. Agent: MCP `wiki_ingest` (xem [[Kiến trúc — Hai chế độ chạy]]).

## Liên quan
- [[Tool — Memory Evolution (tổng quan)]] · [[Tool — Truy hồi (Search, Query, Ask)]] · [[Bản đồ — Kiến trúc kỹ thuật]]
- [[Prompt engineering]] · [[Retrieval Augmented Generation]] · [[LLM Wiki Pattern by Andrej Karpathy]]