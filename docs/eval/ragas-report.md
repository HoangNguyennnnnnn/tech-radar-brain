# RAGAS — chấm câu trả lời của compiled-wiki

> `sb eval ragas` · 2026-09-23 · 12 câu · k=5 · trần 4000 ký tự/context
>
> generator `gemini/gemini-3.6-flash` · judge `gemini/gemini-3.1-flash-lite` · embed `onnx-community/embeddinggemma-300m-ONNX` (judge có fallback chain → model thực tế có thể khác)

## Tổng hợp

| Metric | Điểm | n |
|---|---|---|
| answer_rate | 1.000 | 11 |
| faithfulness | 0.947 | 10 |
| answer_relevancy | 0.850 | 11 |
| context_precision | 0.848 | 11 |
| context_recall | 1.000 | 7 |

> **answer_relevancy 0.850 = 92% trần.** Trần đo được 0.923 = cosine TB giữa câu hỏi và bản diễn đạt lại CÙNG NGHĨA (cùng embedder) — câu trả lời hoàn hảo cũng chỉ chạm quanh mức này, không bao giờ 1.0.

### single-hop

| Metric | Điểm | n |
|---|---|---|
| answer_rate | 1.000 | 11 |
| faithfulness | 0.947 | 10 |
| answer_relevancy | 0.850 | 11 |
| context_precision | 0.848 | 11 |
| context_recall | 1.000 | 7 |

## Abstention (câu KHÔNG trả lời được — đúng là phải từ chối)

Từ chối đúng: 1/1

## Đọc số cho đúng

- Golden set nhỏ, toàn `status: draft` → số là CHỈ BÁO xu hướng, không phải kết luận.
- `answer_rate` = tỷ lệ câu TRẢ LỜI (không 'Không đủ thông tin'). `faithfulness` đo BỊA nên N/A với câu từ chối — đã bị `answer_relevancy` phạt (noncommittal → 0).
- `answer_relevancy` là cosine embedding → so với TRẦN ở trên, không so với 1.0. Câu trả lời thêm chi tiết ngoài câu hỏi làm câu hỏi sinh ngược lệch nhẹ (RAGAS cố ý phạt).
- `context_recall` chỉ tính câu có `answer` tham chiếu; `context_precision` thiếu reference thì dùng chính answer (biến thể *without reference* của ragas).
- Lỗi parse judge: 1 (KHÔNG tính là điểm 0) · lỗi gọi LLM: 0.

## Chi tiết từng câu

| # | Câu hỏi | F | AR | CP | CR |
|---|---|---|---|---|---|
| 1 | A-MEM tổ chức ký ức của agent theo kiểu gì? | 1.00 | 0.85 | 0.50 | — |
| 2 | Mem0 ra quyết định gì khi ghi một fact mới? | 1.00 | 0.80 | 0.75 | — |
| 3 | Self-RAG quyết định khi nào retrieve bằng cơ chế nào? | 1.00 | 0.83 | 1.00 | — |
| 4 | LLM Wiki pattern của Karpathy coi Obsidian là gì? | 0.80 | 0.80 | 0.50 | — |
| 5 | Giá cổ phiếu Anthropic ngày mai là bao nhiêu? | — | — | — | — |
| 6 | Hermes 3 được fine-tune trên dòng mô hình nào? | 1.00 | 0.83 | 1.00 | 1.00 |
| 7 | Hệ thống tìm kiếm ngữ nghĩa hiện đại sử dụng công nghệ gì để biến từ/c | — | 0.85 | 0.75 | 1.00 |
| 8 | Công cụ `wiki_lint` đi kèm với Wiki Compiler App của atomicstrata có c | 0.67 | 0.86 | 1.00 | 1.00 |
| 9 | AutoGPT được phát triển bởi ai? | 1.00 | 0.87 | 1.00 | 1.00 |
| 10 | Nguyên lý nào được áp dụng trong bước Lựa chọn (Selection) của Genetic | 1.00 | 0.86 | 1.00 | 1.00 |
| 11 | Thành phần nào của hệ chuyên gia được mô tả là 'bộ não' của hệ thống v | 1.00 | 0.90 | 0.83 | 1.00 |
| 12 | LLM Wiki App (lucasastorian) là bản cài đặt mã nguồn mở của mô hình nà | 1.00 | 0.90 | 1.00 | 1.00 |
