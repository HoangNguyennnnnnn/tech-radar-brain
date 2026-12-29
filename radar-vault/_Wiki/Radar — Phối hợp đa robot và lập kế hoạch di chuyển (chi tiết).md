---
type: note
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-29'
---

# Phối hợp đa robot và lập kế hoạch di chuyển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phối hợp đa robot và lập kế hoạch di chuyển]] · 4 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Lập kế hoạch di chuyển và phối hợp đa robot đạt được những tiến bộ lớn về tốc độ và tính ổn định truyền thông:
- Bài 2 đề xuất thuật toán lập kế hoạch bao phủ (coverage planning) tăng tốc bằng GPU cho phương tiện chịu ràng buộc độ cong (Dubins vehicle). Bằng cách duyệt cây trạng thái dạng tensor và kết nối lại các nhánh, thuật toán hỗ trợ replanning trực tuyến khi có vật cản mới, giúp giảm đáng kể thời gian tính toán và độ dài quãng đường để phủ 99% diện tích.
- NetVLA (Bài 18) giải quyết xung đột giữa suy luận tập trung (dễ bị trễ mạng) và hành động độc lập (thiếu ngữ cảnh chung) trong thao tác đa robot. Hệ thống xây dựng biểu diễn cảnh 3D liên tục trên edge server và phân phối ngữ cảnh đến các chuyên gia hành động 3D (action experts) đặt tại từng robot, vượt trội 17.7% so với pi0.5 trên RoboFactory.
- MACMAT (Bài 20) hướng tới môi trường động không có bản đồ toàn cục. Bằng cách dùng mô hình Transformer chú ý đồ thị kết hợp bộ nhớ và phân tách đầu ra hành động theo lớp robot, MACMAT cho phép các robot thực hiện các macro-action dài hạn bất đồng bộ mà không lo bị nghẽn do độ trễ tác vụ khác nhau.
- Bài 17 nghiên cứu lý thuyết PPO trong không gian hành động phân rã (factored action spaces). Công trình chứng minh rằng tỉ lệ tầm quan trọng trên toàn bộ hành động chung (joint ratio) dễ gây mất ổn định khi số lượng thành phần lớn, và đề xuất phương pháp trọng số chuyển giao hỗn hợp (Mixture-Transfer Weighting - MTW) nhằm đảm bảo sự cân bằng giữa [[Radar — Phương pháp học tăng cường — an toàn khi triển khai, bất định, lý thuyết hội tụ|hội tụ]] và tính ổn định.

---

## Nguồn (4)
- [[2026-12-15_radar_Tensorized_Anytime_Coverage_Pl|Tensorized Anytime Coverage Planning for Dubins Vehicles]] · [link](https://arxiv.org/abs/2612.17913) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_On_Action-Component_Subset_Rat|On Action-Component Subset Ratios in PPO for Factored Action Spaces]] · [link](https://arxiv.org/abs/2612.17781) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_NetVLA_Networked_Vision-Langua|NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation]] · [link](https://arxiv.org/abs/2612.17748) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Mapless_Asynchronous_Coordinat|Mapless Asynchronous Coordination of Heterogeneous Robot Teams via Multi-Agent Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.17761) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Quy hoạch và Tối ưu Thao tác cho Robot]]