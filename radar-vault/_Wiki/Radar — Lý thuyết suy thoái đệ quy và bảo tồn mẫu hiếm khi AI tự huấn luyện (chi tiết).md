---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-23
---

# Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện]] · 2 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Phân tích lý thuyết và giải pháp cho các hệ thống AI tự huấn luyện trên dữ liệu do chính mình sinh ra:
- **Lý thuyết Suy thoái đệ quy RSD (Bài 39):** Khi AI tự học từ đầu ra của mình qua nhiều cơ chế đồng thời (như tái sử dụng tệp kết quả và tự chọn bài tập), các cơ chế này chia sẻ ngân sách sửa lỗi của mô hình. Bài báo chứng minh rằng các cơ chế khi đứng riêng lẻ đều làm tăng hiệu năng lại có thể kéo lùi hệ thống khi kết hợp lại, tạo ra hiện tượng RSD ngay cả khi hệ thống tự đánh giá của mô hình vẫn báo cáo có tiến bộ.
- **Bảo tồn mẫu hiếm chống [[Radar — Lý thuyết suy thoái đệ quy và bảo tồn mẫu hiếm khi AI tự huấn luyện|Model Collapse]] (Bài 42):** Khi LLM huấn luyện lặp đi lặp lại trên đầu ra của chính nó dưới sự hướng dẫn của bộ kiểm định (verifier), các câu trả lời xác suất thấp nhưng đúng dễ bị biến mất. Phương pháp "chưng cất với trọng số verifier thặng dư" chia tách trọng số verifier thành một ngưỡng dưới chung và phần hiệu chỉnh ước tính từ mẫu. Kỹ thuật này giữ nguyên phân phối mục tiêu của mô hình giáo viên, bảo vệ độ đa dạng ngữ nghĩa và ngăn chặn sự suy thoái chất lượng sinh văn bản.

---

## Nguồn (2)
- [[2026-12-23_radar_Recursive_Self-Deterioration_W|Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement]] · [link](https://arxiv.org/abs/2612.31822) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_Language_Models_Forget_Wh|What Language Models Forget When They Train on Themselves]] · [link](https://arxiv.org/abs/2612.31826) · 📅 Tue, 22 Dec 2026 00:00:00 -0500