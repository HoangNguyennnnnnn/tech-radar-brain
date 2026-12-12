---
type: note
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-12'
---

# Điều khiển chuyển động và lập kế hoạch cho Robot hình người — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người]] · 2 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Việc bắt chước chuyển động con người và lập kế hoạch động lực học ([[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người|kinodynamic planning]]) cho robot hình người gặp nhiều rào cản do sự sụt giảm độ ổn định khi theo vết chuỗi tư thế. [[Radar — Điều khiển chuyển động và lập kế hoạch cho Robot hình người|MimicPhys]] giải quyết vấn đề này bằng cách lan truyền tổn thất tư thế và cân bằng thông qua mô hình thế giới có thể vi phân trong MuJoCo Warp, kết hợp với bộ thích ứng RefHead để giảm lỗi góc khớp và hạn chế tối đa nguy cơ ngã trên 451 clip nhảy AIST++. Trong khi đó, Temporal-Difference Motion Diffusion (TD-MD) tiếp cận bài toán lập kế hoạch thông qua việc tích hợp hàm giá trị định hướng mục tiêu vào mô hình thế giới động học F²OMO. Nhờ cơ chế Rolling Value Guidance và tính toán động lực học kèm vật lý thực tế của robot, TD-MD loại bỏ nhu cầu về mô hình lập kế hoạch cồng kềnh, giúp robot hình người di chuyển chính xác đến các vị trí mục tiêu nằm ngoài cửa sổ dự báo ban đầu.

---

## Nguồn (2)
- [[2026-12-09_radar_MimicPhys_Execution-Aware_Vide|MimicPhys: Execution-Aware Video Motion Capture for Humanoids with a Differentiable World Model]] · [link](https://arxiv.org/abs/2612.12622) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Kinodynamic_Motion_Diffusion_v|Kinodynamic Motion Diffusion via Temporal-Difference Learning]] · [link](https://arxiv.org/abs/2612.12040) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều khiển chuyển động và tự điều chỉnh cho Robot hình người]]