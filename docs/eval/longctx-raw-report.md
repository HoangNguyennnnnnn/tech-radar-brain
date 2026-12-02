# Đối chứng ngữ cảnh dài — wiki đã biên dịch vs đọc thẳng nguồn thô

> `sb eval longctx` · 2026-12-02 · 20 câu có nguồn thô (bỏ 0 câu trang gold không có nguồn thô) · wiki k=5 · thô ≤120,000 ký tự/câu
>
> generator `gemini/gemini-3.6-flash` · judge `gemini/gemini-3.1-flash-lite`

| Nhánh | answer_rate | answer_correctness | answer_relevancy | Ký tự ngữ cảnh TB |
|---|---|---|---|---|
| Wiki (production) | 0.550 | 0.500 | 0.457 | 10,098 |
| Nguồn thô (oracle) | 0.950 | 0.900 | 0.802 | 64,602 |

Theo từng câu (answer_correctness): wiki hơn **0**, thua **8**, hoà **12** / 20.

## Đọc số cho đúng

- Nhánh thô là **oracle**: được cho sẵn đúng nguồn của trang gold, không có lỗi truy hồi → trần trên của đọc-ngữ-cảnh-dài. Wiki phải tự tìm trang trong toàn vault.
- `answer_correctness` = tỷ lệ ý của đáp án tham chiếu mà câu trả lời nêu đúng (judge chỉ thấy câu trả lời + tham chiếu → so được giữa hai nhánh). Câu từ chối = 0.
- Golden set nhỏ, toàn `draft` → chỉ báo xu hướng.

## Chi tiết

| # | Câu hỏi | AC wiki | AC thô | ký tự wiki | ký tự thô |
|---|---|---|---|---|---|
| 1 | Tỷ lệ đồng thuận giữa các người đánh giá đối với tiêu chí Answer relev | 1.00 | 1.00 | 11650 | 15881 |
| 2 | Trí tuệ nhân tạo có bắt buộc phải sử dụng mạng thần kinh (neural netwo | 1.00 | 1.00 | 10868 | 29776 |
| 3 | Trong ví dụ dịch cụm từ "I love you", trọng số chú ý cao nhất mà mô hì | 0.00 | 1.00 | 5539 | 76765 |
| 4 | Tập dữ liệu CrossEp-Know được chia thành bao nhiêu nhóm độ khó dựa trê | 1.00 | 1.00 | 10846 | 120000 |
| 5 | Việc thay đổi cài đặt MAX_THINKING_TOKENS từ 31.999 xuống 10.000 mang  | 0.00 | 1.00 | 11912 | 82519 |
| 6 | Hệ thống sẽ thực hiện hành động gì nếu quá trình phân tích tệp PDF bằn | 0.00 | 1.00 | 10830 | 53091 |
| 7 | Đâu là một ví dụ về phần mềm được liệt kê trong nhóm các mối đe dọa (T | 0.00 | 0.00 | 11835 | 56003 |
| 8 | Tệp tin nào trong wiki đóng vai trò là danh mục liệt kê các trang kèm  | 1.00 | 1.00 | 7847 | 120000 |
| 9 | Mức giá thấp nhất của cổ phiếu Tesla trong vòng 52 tuần qua là bao nhi | 0.00 | 1.00 | 11714 | 45170 |
| 10 | Trong học tăng cường, giá trị chiết khấu (discount rate) gamma được qu | 0.00 | 1.00 | 11116 | 79761 |
| 11 | Tiêu chuẩn nào mà llmwiki hiện đang hỗ trợ để chia sẻ tri thức di động | 1.00 | 1.00 | 8658 | 109202 |
| 12 | Mô hình L2CS-Net sử dụng kiến trúc mạng nào làm nền tảng để trích xuất | 0.00 | 1.00 | 5426 | 51762 |
| 13 | Theo đoạn văn, sai lầm phổ biến của người dùng khi triển khai Redis là | 1.00 | 1.00 | 12051 | 5024 |
| 14 | Để cài đặt các phụ thuộc cần thiết cho hệ thống trong kho lưu trữ Auto | 0.00 | 1.00 | 9848 | 67677 |
| 15 | Dự án Wiki Compiler V3 được xây dựng dựa trên giao thức nào? | 1.00 | 1.00 | 11437 | 21492 |
| 16 | Trong tên gọi nội bộ ERCF-GR, hậu tố "GR" đại diện cho hai yếu tố cụ t | 1.00 | 1.00 | 7542 | 36344 |
| 17 | Sự sụt giảm giá trị của Bitcoin vào năm 2022 đã gây ra hậu quả tài chí | 0.00 | 0.00 | 11930 | 120000 |
| 18 | Khi sử dụng tiện ích mở rộng Chrome của LLM Wiki, địa chỉ mặc định nào | 1.00 | 1.00 | 10977 | 18471 |
| 19 | Tổ chức nào là đơn vị cung cấp bộ dữ liệu ChatBot Arena (GPT-4 Only)? | 0.00 | 1.00 | 8000 | 73665 |
| 20 | Trong lĩnh vực biểu diễn và lập luận tri thức, đồ thị tri thức sử dụng | 1.00 | 1.00 | 11933 | 109431 |
