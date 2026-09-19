# RAGAS — chấm câu trả lời của compiled-wiki

> `sb eval ragas` · 2026-09-19 · 23 câu · k=5 · trần 4000 ký tự/context
>
> generator `gemini/gemini-3.6-flash` · judge `gemini/gemini-3.1-flash-lite` · embed `onnx-community/embeddinggemma-300m-ONNX` (judge có fallback chain → model thực tế có thể khác)

## Tổng hợp

| Metric | Điểm | n |
|---|---|---|
| answer_rate | 1.000 | 22 |
| faithfulness | 1.000 | 22 |
| answer_relevancy | 0.819 | 22 |
| context_precision | 0.813 | 22 |
| context_recall | 0.933 | 15 |

> **answer_relevancy 0.819 = 89% trần.** Trần đo được 0.920 = cosine TB giữa câu hỏi và bản diễn đạt lại CÙNG NGHĨA (cùng embedder) — câu trả lời hoàn hảo cũng chỉ chạm quanh mức này, không bao giờ 1.0.

### multi-hop

| Metric | Điểm | n |
|---|---|---|
| answer_rate | 1.000 | 3 |
| faithfulness | 1.000 | 3 |
| answer_relevancy | 0.824 | 3 |
| context_precision | 0.806 | 3 |
| context_recall | — | 0 |

### single-hop

| Metric | Điểm | n |
|---|---|---|
| answer_rate | 1.000 | 19 |
| faithfulness | 1.000 | 19 |
| answer_relevancy | 0.818 | 19 |
| context_precision | 0.815 | 19 |
| context_recall | 0.933 | 15 |

## Abstention (câu KHÔNG trả lời được — đúng là phải từ chối)

Từ chối đúng: 1/1

## Đọc số cho đúng

- Golden set nhỏ, toàn `status: draft` → số là CHỈ BÁO xu hướng, không phải kết luận.
- `answer_rate` = tỷ lệ câu TRẢ LỜI (không 'Không đủ thông tin'). `faithfulness` đo BỊA nên N/A với câu từ chối — đã bị `answer_relevancy` phạt (noncommittal → 0).
- `answer_relevancy` là cosine embedding → so với TRẦN ở trên, không so với 1.0. Câu trả lời thêm chi tiết ngoài câu hỏi làm câu hỏi sinh ngược lệch nhẹ (RAGAS cố ý phạt).
- `context_recall` chỉ tính câu có `answer` tham chiếu; `context_precision` thiếu reference thì dùng chính answer (biến thể *without reference* của ragas).
- Lỗi parse judge: 0 (KHÔNG tính là điểm 0) · lỗi gọi LLM: 0.

## Chi tiết từng câu

| # | Câu hỏi | F | AR | CP | CR |
|---|---|---|---|---|---|
| 1 | A-MEM tổ chức ký ức của agent theo kiểu gì? | 1.00 | 0.83 | 0.50 | — |
| 2 | Mem0 ra quyết định gì khi ghi một fact mới? | 1.00 | 0.76 | 0.92 | — |
| 3 | Self-RAG quyết định khi nào retrieve bằng cơ chế nào? | 1.00 | 0.86 | 1.00 | — |
| 4 | LLM Wiki pattern của Karpathy coi Obsidian là gì? | 1.00 | 0.78 | 0.58 | — |
| 5 | Giá cổ phiếu Anthropic ngày mai là bao nhiêu? | — | — | — | — |
| 6 | Hermes 3 được fine-tune trên dòng mô hình nào? | 1.00 | 0.82 | 1.00 | 1.00 |
| 7 | Hệ thống tìm kiếm ngữ nghĩa hiện đại sử dụng công nghệ gì để biến từ/c | 1.00 | 0.86 | 0.64 | 1.00 |
| 8 | Công cụ `wiki_lint` đi kèm với Wiki Compiler App của atomicstrata có c | 1.00 | 0.87 | 0.75 | 1.00 |
| 9 | AutoGPT được phát triển bởi ai? | 1.00 | 0.88 | 0.75 | 1.00 |
| 10 | Nguyên lý nào được áp dụng trong bước Lựa chọn (Selection) của Genetic | 1.00 | 0.81 | 1.00 | 1.00 |
| 11 | Thành phần nào của hệ chuyên gia được mô tả là 'bộ não' của hệ thống v | 1.00 | 0.82 | 1.00 | 1.00 |
| 12 | LLM Wiki App (lucasastorian) là bản cài đặt mã nguồn mở của mô hình nà | 1.00 | 0.77 | 1.00 | 1.00 |
| 13 | Vấn đề pháp lý-đạo đức then chốt của Credit Assignment trong AI Tạo si | 1.00 | 0.85 | 0.81 | 1.00 |
| 14 | Hồ sơ chủ nhân (persona) là gì? | 1.00 | 0.72 | 0.70 | 1.00 |
| 15 | Transformer là họ kiến trúc mạng nơ-ron dựa trên cơ chế nào? | 1.00 | 0.83 | 1.00 | 1.00 |
| 16 | Theo trang wiki, Hệ chuyên gia (Expert Systems) mô phỏng khả năng ra q | 1.00 | 0.77 | 1.00 | 1.00 |
| 17 | Mem0 là kiến trúc bộ nhớ gì cho AI agent? | 1.00 | 0.80 | 0.00 | 0.00 |
| 18 | Giá trị của Cosine similarity nằm trong khoảng nào? | 1.00 | 0.89 | 1.00 | 1.00 |
| 19 | Cơ chế 'Nightly Dreaming' trong LLM Wiki được kích hoạt bằng lệnh nào? | 1.00 | 0.82 | 1.00 | 1.00 |
| 20 | Hermes Agent là AI agent tự cải thiện mã nguồn mở của tổ chức nào? | 1.00 | 0.82 | 0.83 | 1.00 |
| 21 | So với RAG cơ bản, Corrective RAG và Self-RAG mỗi loại thêm cơ chế đán | 1.00 | 0.80 | 1.00 | — |
| 22 | A-MEM và Mem0 tiếp cận việc lưu và cập nhật bộ nhớ agent khác nhau ra  | 1.00 | 0.82 | 0.50 | — |
| 23 | Agentic RAG và Modular RAG khác nhau ở điểm cốt lõi nào về kiến trúc? | 1.00 | 0.86 | 0.92 | — |
