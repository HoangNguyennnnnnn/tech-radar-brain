---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-23'
status: draft
source_count: 3
---

# Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá chất lượng và hiệu năng mã nguồn do AI Coding Agent tạo ra]] · 3 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Một chuỗi các nghiên cứu đi sâu vào phân tích chất lượng, khả năng chấp nhận và hiệu năng chạy của mã nguồn do các đại lý AI tạo ra:
- **Dự đoán hợp nhất PR (Bài 1):** Phân tích 65.745 PR do agent tự tạo trên các dự án mã nguồn mở cho thấy các đặc trưng về mô tả PR, tham chiếu issue và thay đổi tài liệu làm tăng đáng kể khả năng PR được hợp nhất. Mô hình LightGBM đạt điểm AUC 0,84 khi dự đoán kết quả merge, tuy nhiên khả năng tổng quát hóa giảm mạnh khi gặp các agent lập trình hoàn toàn mới.
- **Độ tin cậy của bài kiểm thử tự sinh (Bài 2):** Khảo sát trên 742 bài tập Python chỉ ra rằng trong khi phản hồi khi test thành công (test-pass) khá tin cậy, thì hầu hết các phản hồi test thất bại (test-fail) do LLM tạo ra đều không tin cậy (bản thân bài test bị viết sai logic). Việc dùng LLM-as-a-judge để lọc phản hồi lỗi vẫn bỏ sót nhiều bài test hỏng, làm suy giảm chất lượng tinh chỉnh mã.
- **Ước tính hiệu năng tĩnh IPC (Bài 4):** Mã do AI tạo ra thường gặp vấn đề về hiệu năng và khó biên dịch để chạy các công cụ phân tích tĩnh như `llvm-mca`. Phương pháp huấn luyện học tương phản căn chỉnh biểu diễn mã nguồn C với mã hợp ngữ (assembly) giúp ước tính chính xác chỉ số IPC chỉ từ mã nguồn chưa biên dịch (chỉ 2,8% mã mẫu biên dịch được), cải thiện đáng kể các bộ mã hóa như CodeBERT và UniXcoder.

---

## Nguồn (3)
- [[2026-12-23_radar_The_Road_to_Merge_Factors_and_|The Road to Merge: Factors and Early Predictors of Acceptance for Agent-Authored Pull Requests]] · [link](https://arxiv.org/abs/2612.32253) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_The_Reliability_of_Test-Execut|The Reliability of Test-Execution Feedback from LLM-Generated Tests in Code Refinement]] · [link](https://arxiv.org/abs/2612.33596) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Source-Level_Static_Performanc|Source-Level Static Performance Estimation Through Assembly-Supervised Learning]] · [link](https://arxiv.org/abs/2612.34470) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền]]