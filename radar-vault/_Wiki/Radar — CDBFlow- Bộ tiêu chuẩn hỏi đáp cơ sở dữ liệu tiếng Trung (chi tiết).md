---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-29
---

# CDBFlow: Bộ tiêu chuẩn hỏi đáp cơ sở dữ liệu tiếng Trung — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — CDBFlow- Bộ tiêu chuẩn hỏi đáp cơ sở dữ liệu tiếng Trung]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Hỏi đáp cơ sở dữ liệu bằng ngôn ngữ tự nhiên đòi hỏi hệ thống AI phải tự định vị đúng cơ sở dữ liệu, chọn đúng bảng, viết lệnh [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] phân tích và tổng hợp câu trả lời. Bài báo (arXiv:2612.17886v1) công bố [[Radar — CDBFlow- Bộ tiêu chuẩn hỏi đáp cơ sở dữ liệu tiếng Trung|CDBFlow]] – bộ benchmark quy mô lớn dành cho tiếng Trung giúp đánh giá toàn bộ quy trình này. [[Radar — CDBFlow- Bộ tiêu chuẩn hỏi đáp cơ sở dữ liệu tiếng Trung|CDBFlow]] chứa 1.000 câu hỏi phức tạp bao phủ các kịch bản truy vấn đơn bảng, đa bảng trong cùng CSDL, xuyên CSDL và cả các yêu cầu không thể trả lời (unanswerable).

Kết quả thử nghiệm trên 9 hệ thống AI hiện đại nhất cho thấy bài toán này còn rất thách thức: hệ thống tốt nhất chỉ đạt điểm trung bình 55,21 trên 100. Nhờ chú giải chi tiết từng bước, CDBFlow giúp phát hiện nguyên nhân thất bại: ở các câu hỏi xuyên CSDL, nhiều AI đã định vị đúng thực thể nhưng lại trích xuất sai hoặc thiếu giá trị; trong khi ở các câu hỏi không thể trả lời, AI thường thất bại trong việc nhận biết sự thiếu hụt dữ liệu để từ chối truy vấn.

---

## Nguồn (1)
- [[2026-12-15_radar_Benchmarking_Chinese_Database_|Benchmarking Chinese Database Question Answering from Source Discovery to Final Answers]] · [link](https://arxiv.org/abs/2612.17886) · 📅 Mon, 14 Dec 2026 00:00:00 -0500