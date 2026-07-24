---
aliases:
- Reranker
- Cross-Encoder
- Cross Encoder
- Chính xác cao
- re-rank
source_count: 2
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: evergreen
summary: Đọc kỹ lại top-20 bằng cross-encoder (đưa CẢ câu hỏi + trang vào một lượt)
  để xếp lại chính xác hơn; opt-in vì chậm + thiên tiếng Anh.
tags:
- type/concept
- project/algorithms
type: concept
updated: '2026-07-24'
---

# Thuật toán — Reranker (Cross-Encoder)

**Reranker** là bước **tuỳ chọn** (opt-in) đọc kỹ lại vài kết quả đầu để xếp lại cho chuẩn hơn. File:
`embeddings.py` → `rerank()`, gắn hook trong `wiki.py` → `search()`. Trang này giải thích **khác biệt cốt lõi
bi-encoder ↔ cross-encoder** — chỗ nhiều người nhầm.

## 1. Hai kiểu chấm độ liên quan

| | Bi-encoder (dùng ở vòng đầu, [[Cosine similarity|cosine]]) | Cross-encoder (reranker) |
|---|---|---|
| Cách làm | Embed **câu hỏi và trang RIÊNG LẺ** thành 2 vector, rồi so [[Cosine similarity\|cosine]] | Ghép **[câu hỏi + trang] thành MỘT chuỗi**, đưa qua model một lượt, xuất 1 điểm liên quan |
| Nhanh? | **Rất nhanh** — vector trang tính sẵn 1 lần, mỗi query chỉ 1 phép nhân | **Chậm** — phải chạy model cho **từng cặp** (query, trang) |
| Chính xác? | Khá — nhưng bỏ sót liên quan gián tiếp (2 vector "gặp nhau" quá muộn) | **Cao hơn hẳn** — model được nhìn query và trang **cùng lúc**, các từ "chú ý" chéo nhau |

**Trực giác vì sao cross-encoder chuẩn hơn:** bi-encoder giống hai người mô tả một bức tranh **riêng** rồi so lời
mô tả; cross-encoder giống **cùng nhìn một lúc** rồi phán — bắt được những khớp tinh vi (từ này giải thích từ kia)
mà bản mô tả rời đã đánh mất.

## 2. Vì sao chỉ re-score TOP-20 (không phải tất cả)

Cross-encoder tốn ~1 lần chạy model / cặp. Chấm cả nghìn trang thì quá đắt. Nên chiến lược **hai tầng** (chuẩn
của IR hiện đại): (1) [[Thuật toán — Hybrid Search|hybrid]] nhanh lọc còn **top-20**; (2) cross-encoder đọc kỹ và
**xếp lại trong 20 cái đó**. Ta chấp nhận: nếu đáp án không lọt top-20 ở vòng đầu thì reranker không cứu được —
đổi lại chi phí có trần.

## 3. Cách gắn trong dự án

- Bật bằng **env `SB_RERANKER=1`** (toàn cục, CLI/MCP) **hoặc** tham số `rerank=True` truyền từ web — **toggle
  🎯 "Chính xác cao"** ở tab Trò chuyện. Thread qua `search → query_context → answer`, và cả `_traverse` khi kèm [[Thuật toán — Multi-hop & Bandit|Đa bước]].
- Model: `Xenova/ms-marco-MiniLM-L-6-v2` (~22M tham số, huấn luyện trên **MS MARCO**).
- **Van 0-khớp-chữ giữ nguyên**; **offline/thiếu model CE → giữ nguyên thứ tự hybrid** (không sập).

## 4. Số đo (vì sao đáng)

Trên **HotpotQA** (đa-hop, tiếng Anh): hybrid **81 → 91% hit@1**, **77 → 83.2% recall@5**, MRR 0.884 → 0.944
(`docs/eval/bench-rerank-hotpot.md`) — chạm đẳng SOTA **trên CPU, 0 GPU, 0 [[Vector Database|vector DB]]**.

## 5. Vì sao MẶC ĐỊNH TẮT (đánh đổi trung thực)

- **+2–4 giây/câu trên CPU** (phải chạy model cho 20 cặp văn dài).
- **CE MiniLM thiên tiếng Anh** → tiếng Việt/Nhật đã **bão hoà** (recall@5 ~97–100% ở vòng đầu) nên reranker gần
  như không thêm gì, chỉ thêm độ trễ. Golden vault thật: 80% = 80% (không hại, không lợi).
→ để **opt-in**: bật khi câu hỏi **tiếng Anh, đa-hop, cần chính xác cao**; tắt cho chat thường để giữ nhanh.

## 6. Nguồn (THẬT)

- **Cross-encoder re-ranking** — Nogueira & Cho, *"Passage Re-ranking with BERT"* (arXiv 1901.04085, 2019) —
  đặt nền cho monoBERT / cross-encoder rerank.
- **MS MARCO** — bộ dữ liệu ranking quy mô lớn (Bajaj et al., 2016) mà model được huấn luyện.
- Thư viện: cross-encoders của **sentence-transformers**; model chạy qua ONNX (`Xenova/…`).

## Liên quan
- [[Embedding Cache]]
- [[Corrective RAG]]
- [[Re-ranking (RAG)]]
- [[Thuật toán — BM25]]
- [[Thuật toán — Cascade Auto-Wikilink & df-filter]]
- [[Semantic Search]]
- [[Thuật toán — Embeddings (EmbeddingGemma)]]
- [[Thuật toán — Hybrid Search]] · [[Cosine similarity]] · [[Thuật toán — Multi-hop & Bandit]] · [[Tool — Truy hồi (Search, Query, Ask)]]
- [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)]]

## Cập nhật [2026-07-23]

[[RAPTOR (RAG)]] (Recursive Abstractive Processing for Tree-Organized Retrieval) là một phương pháp xây dựng các bản tóm tắt phân cấp (hierarchical summaries) để cải thiện [[Retrieval Augmented Generation|RAG]]. Nó được đề cập trong ngữ cảnh của [[Streaming Knowledge Compilation]] như một trong những phương pháp biên dịch tri thức liên quan.

**Đặc điểm chính:**
*   **Tóm tắt phân cấp:** [[RAPTOR (RAG)]] xây dựng các bản tóm tắt theo cấu trúc cây, cho phép tổ chức thông tin ở nhiều cấp độ trừu tượng khác nhau. Điều này giúp hệ thống truy xuất thông tin ở mức độ chi tiết phù hợp với truy vấn.
*   **Xử lý trừu tượng đệ quy:** Quá trình này có thể liên quan đến việc tóm tắt các đoạn văn bản nhỏ hơn thành các bản tóm tắt lớn hơn, sau đó tóm tắt các bản tóm tắt đó, tạo ra một cấu trúc phân cấp.
*   **Cải thiện [[Retrieval Augmented Generation|RAG]]:** Bằng cách cung cấp một cấu trúc tri thức được tổ chức tốt hơn, [[RAPTOR (RAG)]] nhằm mục đích giảm "retrieval noise" (nhiễu truy xuất) và cải thiện chất lượng của các tài liệu được truy xuất, từ đó nâng cao hiệu suất của [[Retrieval Augmented Generation|RAG]].

**Liên quan đến [[Streaming Knowledge Compilation]]:**
[[RAPTOR (RAG)]] được liệt kê trong phần "Related Work" (Công việc liên quan) của nghiên cứu về [[Streaming Knowledge Compilation]] và [[Online WiCER]].
*   **Biên dịch tri thức:** Giống như [[Online WiCER]], [[RAPTOR (RAG)]] là một phương pháp biên dịch tri thức. Tuy nhiên, [[RAPTOR (RAG)]] tập trung vào việc xây dựng các bản tóm tắt phân cấp, trong khi [[Online WiCER]] tập trung vào việc quản lý tri thức trong môi trường streaming và chủ động ghim thông tin quan trọng vào [[KV Cache]].
*   **Giả định corpus tĩnh:** Các phương pháp như [[RAPTOR (RAG)]], [[GraphRAG]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống đều giả định một corpus tĩnh. [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng các khái niệm này để giải quyết vấn đề corpus thay đổi liên tục.

[[RAPTOR (RAG)]] đại diện cho một hướng nghiên cứu trong việc cấu trúc hóa tri thức để tối ưu hóa việc truy xuất và tạo sinh của [[Large Language Model|LLM]], nhưng nó không trực tiếp giải quyết thách thức của các corpus thông tin động mà [[Streaming Knowledge Compilation]] nhắm đến.

## Cập nhật [2026-07-24]

[[RAG-RL]] là một hướng nghiên cứu nổi bật trong [[Retrieval Augmented Generation]] (RAG) tập trung vào việc sử dụng [[Học tăng cường]] (Reinforcement Learning - RL) để huấn luyện đồng thời cả bộ truy xuất (retriever) và bộ tạo sinh (generator) của hệ thống RAG.

**Mục tiêu:**
*   **Tối ưu hóa end-to-end**: Thay vì tối ưu hóa riêng lẻ từng thành phần (truy xuất và tạo sinh), RAG-RL tìm cách tối ưu hóa toàn bộ quy trình RAG như một hệ thống thống nhất.
*   **Cải thiện sự phối hợp**: Đảm bảo rằng bộ truy xuất cung cấp thông tin tối ưu cho bộ tạo sinh, và bộ tạo sinh sử dụng thông tin đó một cách hiệu quả nhất.
*   **Học từ phản hồi**: Sử dụng phản hồi từ môi trường (ví dụ: đánh giá chất lượng câu trả lời) để điều chỉnh và cải thiện cả hai thành phần.

**Cách thức hoạt động:**
Trong RAG-RL, quy trình RAG được coi là một tác vụ tuần tự, nơi bộ truy xuất và bộ tạo sinh là các tác nhân hoặc các phần của một tác nhân lớn hơn.
1.  **Bộ truy xuất**: Học cách chọn các tài liệu (hoặc đoạn văn) tối ưu dựa trên truy vấn và trạng thái hiện tại.
2.  **Bộ tạo sinh**: Học cách tạo ra câu trả lời chất lượng cao dựa trên truy vấn và các tài liệu được cung cấp bởi bộ truy xuất.
3.  **Phần thưởng (Reward)**: Một hàm phần thưởng được thiết kế để đánh giá chất lượng của câu trả lời cuối cùng (ví dụ: độ chính xác, độ liên quan, tính đầy đủ). Phần thưởng này được sử dụng để cập nhật các chính sách của cả bộ truy xuất và bộ tạo sinh thông qua các thuật toán RL.

**Lợi ích:**
*   Có khả năng đạt được hiệu suất cao hơn so với các phương pháp tối ưu hóa từng phần.
*   Giúp hệ thống RAG thích nghi tốt hơn với các miền dữ liệu và tác vụ cụ thể.
*   Giải quyết vấn đề "curriculum learning" (học theo chương trình) để huấn luyện các mô hình phức tạp.

[[RAG-RL]] là một hướng đi đầy hứa hẹn để nâng cao khả năng của [[Retrieval Augmented Generation]] bằng cách khai thác sức mạnh của [[Học tăng cường]] để tạo ra các hệ thống thông minh và tự tối ưu hóa hơn.