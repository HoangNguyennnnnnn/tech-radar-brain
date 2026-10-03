---
type: concept
aliases:
- Multi-hop
- Multihop
- Đa bước
- Compositional retrieval
- Bandit frontier
- Traversal
source_count: 0
status: evergreen
summary: 'Câu bắc cầu A→B→C: đi theo wikilink qua nhiều trang (search→read→follow→sufficiency→replan),
  chọn trang kế bằng bandit (đúng − trùng + khám phá).'
tags:
- type/concept
- project/algorithms
updated: '2026-10-03'
---

# Thuật toán — Multi-hop & Bandit

Truy hồi **đa bước** cho câu hỏi **bắc cầu** (A liên quan gì tới C, mà không trang nào nói thẳng). File:
`wiki.py` → `answer_multihop()` → `_traverse()` → `_bandit_pick()`. Trang này giải thích **vòng lặp traversal**
và **công thức bandit** đến bản chất.

## 1. Vì sao top-k một phát KHÔNG đủ

Câu "A liên quan gì tới C?" cần đi **A → B → C** khi không trang nào chứa cả A lẫn C. Tìm kiếm một phát chỉ
trả trang gần A hoặc gần C, không **ghép** được. Cần **đi qua nhiều trang, lần theo liên kết** — như thám tử
đi từ manh mối này sang manh mối kế.

## 2. Vòng lặp compositional (đúng `_traverse`)

```
chọn chiến lược:  câu có thực thể → SEARCH-FIRST ;  câu mở/liệt kê → BROWSE-FIRST (đọc index.md trước)
seed frontier = kết quả search (giữ thứ hạng title-boost)
lặp tới khi dừng:
   chọn trang kế trong frontier  ← BANDIT (§3)
   đọc trang → gộp vào "bằng chứng"
   thêm các wikilink RA của trang đó vào frontier   ← cầu sang hop kế
   hỏi LLM: "bằng chứng ĐỦ trả lời chưa?" (chấm 1–5)  ← sufficiency
dừng khi:  đủ (≥4)  /  hết budget Tmax=15  /  patience=3 bước không thêm link mới
```

- **search-first vs browse-first:** câu có tên riêng thì bắt đầu từ tìm kiếm; câu mở ("tổng quan…") thì đọc
  `index.md` trước để lấy bản đồ rồi mới đi.
- **sufficiency (`_judge_answerable` ngưỡng ≥ 4):** dừng sớm khi đã đủ — khỏi đọc thừa. (Cùng hàm với [[WiCER (Wiki-memory Compile, Evaluate, Refine)|WiCER]]
  nhưng truyền `on_parse_fail=1` → LLM trả rác thì coi là **chưa đủ**, cứ đi tiếp, không dừng nhầm.)
- **patience & Tmax:** hai phanh chống lang thang vô hạn khi không có LLM hoặc câu không có lời giải.

## 3. Bandit — chọn trang kế thế nào (công thức)

Ở mỗi bước có nhiều trang trong frontier. Chọn theo **phần thưởng** cân bằng 3 lực:

```
reward(trang) = rel − 0.25·red + 0.1·UCB

rel  = max( cosine(query, trang) , seed_boost )      ← ĐÚNG: liên quan câu hỏi
red  = max cosine(trang, mọi trang ĐÃ đọc)           ← TRÙNG: phạt đọc lại thứ na ná
UCB  = √( log(steps+2) / (1 + số_wikilink_trỏ_tới_trang) )   ← KHÁM PHÁ: ưu tiên trang ít "bằng chứng"
```

- **rel (khai thác):** trang càng hợp câu hỏi càng đáng đọc. `seed_boost` giữ thứ hạng của tìm kiếm (đã có
  title-boost/[[Thuật toán — BM25|BM25]]) để bandit không bỏ qua trang-đúng-tên chỉ vì [[Cosine similarity|cosine]] trung bình.
- **red (đa dạng):** trừ điểm nếu trang **trùng nội dung** trang đã đọc → tránh phí budget đọc lại.
- **UCB (khám phá):** thưởng nhẹ cho trang **chưa được nhiều link trỏ tới** — công thức *Upper Confidence Bound*
  của bài toán multi-armed bandit: "thử cái ít dữ liệu, biết đâu tốt".

### Ví dụ chọn
Cửa **X**: đúng 0.70 nhưng trùng 0.60 → 0.70 − 0.25·0.60 = **0.55**.
Cửa **Y**: đúng 0.60, trùng 0.10 → 0.60 − 0.025 = **0.575** → **chọn Y**. Y "kém đúng" hơn chút nhưng **mới mẻ**,
đáng đi hơn X (vốn lặp thứ đã đọc).

## 4. Bài học tinh chỉnh (vượt bài gốc)

Bài gốc phạt trùng kiểu **NHÂN** (`rel·(1−red)`). Trên wiki, hai trang liên quan (vd [[GraphRAG]] ↔ [[Knowledge Graph]])
có [[Cosine similarity|cosine]] cao **nhưng CẢ HAI đều đúng** → phạt nhân quá mạnh làm **mất gold −25pp recall**. → đổi sang **phạt TRỪ
NHẸ** (hệ số `W=0.25`): relevance vẫn chiếm ưu thế, đa dạng chỉ *nudge*. Đây là điều chỉnh **có số hậu thuẫn**
(`docs/eval/multihop-report.md`: bandit ≥ FIFO, độ trùng đọc thấp hơn 0.572 < 0.582).

## 5. Thoái lui an toàn

- Thiếu embedding → không tính được rel/red → **rơi về FIFO** (đọc theo thứ tự vào frontier), không sập.
- LLM lỗi ở sufficiency → cứ traverse tiếp tới budget; patience/Tmax chặn lặp vô hạn.

## 6. Trên web

Bật bằng **toggle 🔎 "Đa bước"** ở tab Trò chuyện (`answer_multihop` nhận thêm `history` → hiểu câu tiếp nối;
trả `steps`/`strategy`). Trước đây chỉ có ở CLI `sb wiki ask --multihop` / MCP `wiki_read`.

## 7. Nguồn (THẬT + minh bạch)

- **Multi-armed bandit / UCB1** — Auer, Cesa-Bianchi, Fischer, *"Finite-time Analysis of the Multiarmed Bandit
  Problem"* (2002): nền của công thức UCB (khai thác ↔ khám phá).
- **[[PageRank]]/relevance** cho `rel` xem [[Thuật toán — Graph Boost (PPR)]].
- **Paper THẬT (đã [[Tool — Ingest & WiCER|ingest]]):** `arXiv 2510.18633` = *"Query Decomposition for RAG: Balancing Exploration-Exploitation"*
  (bandit frontier) và `2605.25480` = *"Retrieval as Reasoning: Self-Evolving Agent-Native Retrieval via [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]"*
  (compositional multi-hop) — **cả hai CÓ THẬT trên arXiv**, đã tải về `00_Inbox` và ingest. Trang bám **mã nguồn
  thật** (`_traverse`, `_bandit_pick`) + UCB1 + hai paper trên. *(Bản nháp trước gọi chúng "future-dated" — SAI.)*

## Liên quan
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[Thompson Sampling]]
- [[Multi-Armed Bandit (MAB)]]
- [[GraphRAG]]
- [[Thuật toán — Hybrid Search]] · [[Thuật toán — Graph Boost (PPR)]] · [[Thuật toán — Reranker (Cross-Encoder)]]
- [[Tool — Truy hồi (Search, Query, Ask)]] · [[Retrieval Augmented Generation]] · [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]