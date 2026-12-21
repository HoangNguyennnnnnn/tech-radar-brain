---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-21
---

# Gia tốc huấn luyện kỹ năng robot dạng người qua Floating-Base Distillation — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Gia tốc huấn luyện kỹ năng robot dạng người qua Floating-Base Distillation]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Huấn luyện RL trên robot dạng người rất tốn kém vì mô phỏng chuyển động của đôi chân chiếm phần lớn chi phí tính toán. Giải pháp thông thường là chỉ điều khiển phần thân trên qua giao diện gốc tự do (floating-base), nhưng mô hình lý thuyết hóa này lại khiến kỹ năng bị lỗi khi chuyển sang WBC thực tế. [[Radar — Gia tốc huấn luyện kỹ năng robot dạng người qua Floating-Base Distillation|Mimic FBC]] khắc phục bằng cách sử dụng RL huấn luyện mô hình FBC bắt chước đúng quỹ đạo thân trên của WBC, tích hợp cả phân bố ngẫu nhiên động lực học (DR) và lực nhiễu loạn ở điểm cuối kẹp (end-effector). Nhờ đó, các kỹ năng thao tác hộp thu được có thể chuyển giao hoàn hảo sang bộ điều khiển WBC đầy đủ.

---

## Nguồn (1)
- [[2026-12-16_radar_Floating-Base_Distillation_Acc|Floating-Base Distillation: Accelerating RL Skill Training over Humanoid Whole-Body Controllers]] · [link](https://arxiv.org/abs/2612.19425) · 📅 Tue, 15 Dec 2026 00:00:00 -0500