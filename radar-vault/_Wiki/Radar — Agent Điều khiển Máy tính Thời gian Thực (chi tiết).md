---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2027-01-01
---

# Agent Điều khiển Máy tính Thời gian Thực — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent Điều khiển Máy tính Thời gian Thực]] · 2 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Việc điều khiển máy tính bằng [[AI Agent]] đang dịch chuyển từ giao diện dòng lệnh (CLI) sang giao diện người dùng trực quan (GUI). Youtu-VL-GUI sử dụng mô hình dạng nén, huấn luyện bằng Học tăng cường trên môi trường desktop thực tế kết hợp cây tiền tố (prefix tree) để phân bổ gán lỗi/thưởng cho từng bước thao tác. Mô hình chứng minh khả năng chạy ổn định trên macOS, Windows và Ubuntu. 

Song song đó, SkyCUA giải quyết vấn đề độ trễ khi tạo chuỗi suy luận (CoT) trước mỗi lần click. Khung làm việc này chưng cất (distill) trạng thái ẩn từ một mô hình giáo viên chậm sang các vị trí hành động nhanh (fast action slots), cho phép agent dự đoán hành động tức thì. Khi gặp tác vụ khó, SkyCUA sẽ chuyển hướng xử lý về mô hình chậm để lập kế hoạch ngắn hạn rồi giao lại cho luồng nhanh thực thi, giảm đáng kể thời gian phản hồi trong các tác vụ thời gian thực và game.

---

## Nguồn (2)
- [[2027-01-01_radar_Youtu-VL-GUI_A_Compact_GUI-Onl|Youtu-VL-GUI: A Compact GUI-Only Agent Toward High-Performance Computer Use]] · [link](https://arxiv.org/abs/2612.48633) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_SkyCUA_Towards_Real-Time_Compu|SkyCUA: Towards Real-Time Computer-Use Agents]] · [link](https://arxiv.org/abs/2612.48821) · 📅 2026-12-31T00:00:00.000Z