---
aliases:
- TTT-E2E
- Test-Time Training
- Object Navigation
- DAgger
- Continual Learning
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-21'
---

# Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-21

## Điểm chính

- Khung TTT-E2E cho phép robot tự điều chỉnh và học liên tục (continual learning) ngay tại thời điểm kiểm thử (test-time) trong môi trường mới.
- Sử dụng tín hiệu sửa lỗi thưa thớt từ DAgger (chỉ cần dưới 5% hành động được gán nhãn sửa lỗi khi tác vụ thất bại).
- Tối ưu hóa khởi tạo chính sách bằng kỹ thuật meta-learning trên các luồng tác vụ giả lập trước khi triển khai.
- Vượt trội hơn các phương pháp tinh chỉnh trực tuyến (online [[Radar — Mô hình ngôn ngữ lớn & Kỹ thuật tối ưu|fine-tuning]]) và cạnh tranh tốt với các mô hình lớn hơn có cảm biến bổ sung.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training (chi tiết)|Tối ưu hoá chính sách chuyển hướng robot bằng Test-Time Training — chi tiết]]

## Nguồn (1)
- [[2026-12-19_radar_End-to-End_Test-Time_Training_|End-to-End Test-Time Training for Object Navigation]] · [link](https://arxiv.org/abs/2612.27496) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Chẩn đoán offline cho chính sách học bắt chước trên robot]]
- [[Radar — Sai lệch Khi Sử dụng Mô hình Thế giới Làm Đánh giá Viên Cho Robot]]
- [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ]]