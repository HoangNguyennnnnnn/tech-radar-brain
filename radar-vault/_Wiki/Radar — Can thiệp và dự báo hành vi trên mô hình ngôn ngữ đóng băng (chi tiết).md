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

# Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Can thiệp và dự báo hành vi trên mô hình ngôn ngữ đóng băng]] · 2 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các phát hiện mới về khả năng tối ưu và khai thác thông tin từ các mô hình ngôn ngữ lớn ở trạng thái đóng băng (không cập nhật trọng số base model):
- **Giải mã kế hoạch hành vi nội tại (Bài 23):** Khi agent thực thi theo chuỗi (suy luận -> gọi tool -> quan sát), accelerator thường rơi vào trạng thái chờ. Nghiên cứu chỉ ra rằng quyết định gọi tool ở các bước tiếp theo ($k=1, 3, 5$) đã được cam kết và mã hóa sẵn trong trạng thái ẩn residual-stream ở độ sâu 75%. Bộ thăm dò MLP nhỏ đọc trạng thái này đạt độ chính xác cao hơn từ 12-30 điểm phần trăm so với việc yêu cầu chính mô hình phát biểu bằng lời (verbalized predictions) qua Chain-of-Thought.
- **Học tăng cường cho [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|hệ thống Agent]] đóng băng (Bài 22):** Tổng quan các giải pháp tối ưu hóa bên ngoài bao gồm: tối ưu hóa prompt hộp đen, bộ điều hợp RAG dựa trên phần thưởng (xác định thời điểm và nội dung truy xuất), và điều phối đa đại lý. Đây là hướng đi cấp thiết trong bối cảnh hạ tầng AI và bộ nhớ toàn cầu đang bị thắt chặt nguồn cung.

---

## Nguồn (2)
- [[2026-12-23_radar_Reinforcement_Learning_for_AI_|Reinforcement Learning for AI Agents with Frozen LLMs]] · [link](https://arxiv.org/abs/2612.31743) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Reading_the_Plan_Multi-Horizon|Reading the Plan: Multi-Horizon Future-Action Prediction from Frozen Hidden States in LLM Agents]] · [link](https://arxiv.org/abs/2612.31866) · 📅 Tue, 22 Dec 2026 00:00:00 -0500