# Đối chứng ngữ cảnh dài — wiki đã biên dịch vs đọc thẳng nguồn thô

> `sb eval longctx` · 2026-12-02 · 14 câu có nguồn thô (bỏ 1 câu trang gold không có nguồn thô) · wiki k=5 · thô ≤120,000 ký tự/câu
>
> generator `gemini/gemini-3.6-flash` · judge `gemini/gemini-3.1-flash-lite`

| Nhánh | answer_rate | answer_correctness | answer_relevancy | Ký tự ngữ cảnh TB |
|---|---|---|---|---|
| Wiki (production) | 1.000 | 1.000 | 0.833 | 9,371 |
| Nguồn thô (oracle) | 0.643 | 0.643 | 0.511 | 37,045 |

Theo từng câu (answer_correctness): wiki hơn **5**, thua **0**, hoà **9** / 14.

## Đọc số cho đúng

- Nhánh thô là **oracle**: được cho sẵn đúng nguồn của trang gold, không có lỗi truy hồi → trần trên của đọc-ngữ-cảnh-dài. Wiki phải tự tìm trang trong toàn vault.
- `answer_correctness` = tỷ lệ ý của đáp án tham chiếu mà câu trả lời nêu đúng (judge chỉ thấy câu trả lời + tham chiếu → so được giữa hai nhánh). Câu từ chối = 0.
- Golden set nhỏ, toàn `draft` → chỉ báo xu hướng.

## Chi tiết

| # | Câu hỏi | AC wiki | AC thô | ký tự wiki | ký tự thô |
|---|---|---|---|---|---|
| 1 | Hermes 3 được fine-tune trên dòng mô hình nào? | 1.00 | 1.00 | 4790 | 45170 |
| 2 | Hệ thống tìm kiếm ngữ nghĩa hiện đại sử dụng công nghệ gì để biến từ/c | 1.00 | 1.00 | 9370 | 3474 |
| 3 | Công cụ `wiki_lint` đi kèm với Wiki Compiler App của atomicstrata có c | 1.00 | 0.00 | 11142 | 18848 |
| 4 | AutoGPT được phát triển bởi ai? | 1.00 | 0.00 | 7069 | 12764 |
| 5 | Nguyên lý nào được áp dụng trong bước Lựa chọn (Selection) của Genetic | 1.00 | 0.00 | 12072 | 29285 |
| 6 | Thành phần nào của hệ chuyên gia được mô tả là 'bộ não' của hệ thống v | 1.00 | 0.00 | 10097 | 29776 |
| 7 | LLM Wiki App (lucasastorian) là bản cài đặt mã nguồn mở của mô hình nà | 1.00 | 1.00 | 7393 | 54244 |
| 8 | Vấn đề pháp lý-đạo đức then chốt của Credit Assignment trong AI Tạo si | 1.00 | 1.00 | 11187 | 120000 |
| 9 | Transformer là họ kiến trúc mạng nơ-ron dựa trên cơ chế nào? | 1.00 | 1.00 | 4000 | 34945 |
| 10 | Theo trang wiki, Hệ chuyên gia (Expert Systems) mô phỏng khả năng ra q | 1.00 | 1.00 | 11564 | 29776 |
| 11 | Mem0 là kiến trúc bộ nhớ gì cho AI agent? | 1.00 | 1.00 | 10793 | 120000 |
| 12 | Giá trị của Cosine similarity nằm trong khoảng nào? | 1.00 | 0.00 | 12021 | 780 |
| 13 | Cơ chế 'Nightly Dreaming' trong LLM Wiki được kích hoạt bằng lệnh nào? | 1.00 | 1.00 | 11916 | 5018 |
| 14 | Hermes Agent là AI agent tự cải thiện mã nguồn mở của tổ chức nào? | 1.00 | 1.00 | 7780 | 14547 |
