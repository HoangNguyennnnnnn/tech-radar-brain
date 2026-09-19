---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Khung đánh giá sử dụng LLM làm giám khảo kết hợp kiểm định cấu trúc Kripke, đạt hệ số tương quan Pearson 0.940 với chuyên gia con người."
aliases: ["Kripke structure M"]
---

# LLM-as-Judge Evaluation and Kripke Structure M

Khung đánh giá sử dụng LLM làm giám khảo (LLM-as-judge) kết hợp kiểm định cấu trúc Kripke và đối chiếu chuyên gia con người với hệ số tương quan Pearson r đạt 0.940.

## Phương pháp Kiểm định và Độ tin cậy của Giám khảo LLM
Để đảm bảo tính khách quan trong việc chấm điểm chất lượng câu trả lời, một chuyên gia miền độc lập đã đánh giá một mẫu phân tầng gồm 100 cặp câu hỏi - câu trả lời bao trùm toàn bộ 5 điều kiện khác nhau. Kết quả kiểm định cho thấy mô hình giám khảo ([[Claude Sonnet|Claude Sonnet API]] theo điều khoản dịch vụ chuẩn) đạt độ tương quan cực kỳ cao so với đánh giá của con người:
- Hệ số tương quan Pearson r đạt **0.940**.
- Hệ số Spearman ρ đạt **0.928** với $p < 10^{-43}$.
- Hệ số Kendall τ đạt **0.873** với $p < 10^{-25}$.
- Tỷ lệ đồng thuận chính xác tuyệt đối ([[Exact agreement]]) đạt **75.0%** (75/100 mẫu).
- Tỷ lệ đồng thuận trong phạm vi 1 điểm đạt **99.0%** (99/100 mẫu).
- Sai số tuyệt đối trung bình (Mean absolute error) là **0.26**.
- Độ lệch chuẩn tính bằng điểm LLM trừ điểm con người (Bias) là **+0.06**.

Giám khảo được hiệu chuẩn tốt ở mọi điều kiện với Pearson r $\ge 0.89$ và độ lệch không đáng kể $|\Delta_{\text{mean}}| \le 0.17$. Chi tiết theo từng điều kiện thử nghiệm:
- **Điều kiện FC raw** (30 mẫu): Điểm trung bình LLM = 3.50, Con người = 3.50, Pearson $r = 0.890$, Đồng thuận chính xác = 16/30.
- **Điều kiện RAG** (30 mẫu): Điểm trung bình LLM = 3.40, Con người = 3.23, Pearson $r = 0.912$, Đồng thuận chính xác = 24/30.
- **Điều kiện Wiki blind** (31 mẫu): Điểm trung bình LLM = 2.26, Con người = 2.19, Pearson $r = 0.975$, Đồng thuận chính xác = 27/31.
- **Điều kiện WiCER iter 1** (6 mẫu): Điểm trung bình LLM = 2.00, Con người = 2.17, Pearson $r = 0.937$, Đồng thuận chính xác = 5/6.
- **Điều kiện WiCER iter 2** (3 mẫu): Điểm trung bình LLM = 3.00, Con người = 3.00, Pearson $r = 1.000$, Đồng thuận chính xác = 3/3.

## Mô hình hóa Hệ thống và Thống kê Lỗi
Hệ thống bê tông $M$ được biểu diễn dưới dạng Kripke structure $M = (S, S_0, R, L)$. Tập hợp các câu hỏi thăm dò đạt điểm $\le 1$ tại bước lặp $t$ được ký hiệu là $F_t \subseteq Q_{\text{probe}}$. 

Khi so sánh chi tiết điểm số từng câu hỏi, các nhà nghiên cứu phát hiện ra 557 trường hợp ở 15 chủ đề full-context mà mô hình Full-Context đạt điểm 1 (lỗi nghiêm trọng) nhưng RAG lại đạt từ 4 điểm trở lên. Ngược lại, việc áp dụng biên dịch mù cho thấy điểm số chỉ đạt từ 2.14 đến 2.32 (tỷ lệ lỗi nghiêm trọng từ $53\%$ đến $60\%$), trong khi full-context thô đạt 3.46. Các mức nén wiki cũng ghi nhận:
- **Wiki-light** (mục tiêu nén 75%): đạt tỷ lệ nén thực tế $35.4\%$, điểm chất lượng 2.32, và thời gian TTFT nhanh gần 3 lần so với FC raw (0.38 s so với 1.06 s).
- **Wiki-moderate** (mục tiêu nén 50%): đạt tỷ lệ nén thực tế $12.2\%$, điểm chất lượng 2.25.
- **Wiki-aggressive** (mục tiêu nén 25%): đạt tỷ lệ nén thực tế $8.2\%$, điểm chất lượng 2.14.

Xem thêm các chiến lược đánh giá chi tiết tại [[LLM-as-Judge Evaluation]] và [[Retrieval & Search Performance Metrics]].

## Liên quan
- [[Self-verification (LLM)]]
- [[Kiến trúc Tự động hóa và Kiểm tra Sức khỏe LLM Wiki]]
- [[LM vs LM]]