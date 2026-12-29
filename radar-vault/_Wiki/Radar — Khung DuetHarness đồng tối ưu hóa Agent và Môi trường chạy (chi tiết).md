---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Năng lực của một [[AI Agent]] phụ thuộc vào hai yếu tố: "bộ não" suy luận của nó (policy) và "môi trường" API/chạy mã tương tác với bên ngoài ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]). Các phương pháp cũ thường chỉ nâng cấp một trong hai. [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy|DuetHarness]] áp dụng Lý thuyết Trò chơi để huấn luyện cả hai cùng tiến hóa: [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] tự điều chỉnh để dễ dùng hơn cho Agent, và Agent học cách khai thác [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] tốt hơn qua từng vòng lặp. Sự phối hợp ăn ý này giúp [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|hệ thống Agent]] đạt hiệu suất vượt trội trong các tác vụ thực thi phần mềm phức tạp.

---

## Nguồn (1)
- [[2026-12-22_radar_DuetHarness_Bidirectional_Poli|DuetHarness: Bidirectional Policy-Harness Co-Optimization for LLM Agents]] · [link](https://arxiv.org/abs/2612.30014) · 📅 Mon, 21 Dec 2026 00:00:00 -0500