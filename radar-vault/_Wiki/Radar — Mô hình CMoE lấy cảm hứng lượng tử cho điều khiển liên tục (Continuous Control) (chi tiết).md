---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-22
status: draft
source_count: 1
---

# Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình CMoE lấy cảm hứng lượng tử cho điều khiển liên tục (Continuous Control)]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

Kiến trúc Chuyên gia kết hợp (MoE) rất thành công trên LLM nhưng khi áp dụng vào robot/điều khiển liên tục thì các chuyên gia thường bị trùng lặp chức năng hoặc ngưng hoạt động (expert collapse). CMoE giải quyết bằng toán học lượng tử: dùng ma trận mật độ để chia các chuyên gia thành các cặp đối lập (tích cực/tiêu cực) và buộc chúng phải vuông góc (trực giao) với nhau về mặt tính năng. Nhờ đó, mô hình điều khiển robot có thể tăng quy mô tham số lên lớn hơn nhiều mà vẫn giữ được tính ổn định cao trước các thay đổi bất ngờ của môi trường vật lý.

---

## Nguồn (1)
- [[2026-12-22_radar_Quantum-Inspired_Contrastive_M|Quantum-Inspired Contrastive Mixture-of-Experts for Continuous Control]] · [link](https://arxiv.org/abs/2612.29460) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
