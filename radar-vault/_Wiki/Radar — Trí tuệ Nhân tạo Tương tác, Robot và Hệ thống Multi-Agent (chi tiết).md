---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Trong lĩnh vực điều khiển robot và Embodied AI, kỹ thuật [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent|Reward-Tilted Noise]] (RTN) tối ưu hóa phân bố nhiễu đầu vào của chính sách robot đã đóng băng thông qua critic đánh giá giá trị hành động. Kỹ thuật này nâng cao tần suất thực thi các hành vi thành công mà không cần tính đạo hàm qua bộ sinh hay critic khi triển khai, nâng tỷ lệ thành công trên MetaWorld đạt 67.6% và LIBERO-10 đạt 46.8%.

Nghiên cứu về khả năng nhận thức chủ động (Active Perception) phát hiện ra các VLM đông lạnh như Qwen3.8-27B có thể tự lập chiến lược khám phá góc nhìn bị che khuất bằng cách đưa ra bằng chứng cần thiết và dự đoán kết quả hành động. Trên ESI-Bench, mô hình đạt độ chính xác 72.8%, vượt các baseline khám phá chuyên biệt 11.2 điểm. Khung APRO cung cấp bộ thử nghiệm 480 tác vụ mô phỏng vật lý nhằm đánh giá khả năng chuyển đổi từ nhận thức vật lý sang hành động tương tác của AI agent.

Về thiết kế công nghiệp, bộ dữ liệu PrimAsm giới thiệu 884K thể hiện CAD và 1.8M ràng buộc hình học nguyên thủy giữa các bề mặt B-Rep. Mô hình GeCoNet đi kèm đạt độ gợi nhớ 73.02% trong việc dự đoán mối quan hệ lắp ráp mà không phụ thuộc vào phép quay độc lập của chi tiết. Bài toán định vị robot khi gặp tình trạng bỏ sót RGB-D liên tục được tối ưu qua mô hình xác suất thích ứng, chứng minh các lượt bỏ sót có tương quan không nên bị tính là bằng chứng độc lập về sự biến mất của vật thể.

Trong mảng Multi-Agent, khung MASH tối ưu hóa hạ tầng agent ở 3 cấp độ (Nút, Cạnh, Đồ thị), giúp khắc phục tình trạng trùng lặp chẩn đoán lỗi và giảm chi phí sửa chữa. Thuật toán LION mang mô hình thế giới (world model) vào bài toán hợp tác ad-hoc N-agent (NAHT), giúp giảm từ 52 đến 123 lần số bước tương tác môi trường so với phương pháp model-free POAM trên StarCraft. Về ứng dụng cá nhân, LightMem-Ego xây dựng kiến trúc bộ nhớ đa phương thức phân cấp (ngắn hạn, dài hạn, hiện tại) lưu trữ luồng góc nhìn thứ nhất (egocentric audio/visual), hỗ trợ trợ lý AI cá nhân ghi nhớ thói quen, tìm đồ vật và nhắc lại hội thoại hàng ngày.

---

## Nguồn (9)
- [[2026-12-04_radar_Reward-Tilted_Noise_for_Genera|Reward-Tilted Noise for Generative Robot Policies]] · [link](https://arxiv.org/abs/2612.03730) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Rethinking_Active_Perception_w|Rethinking Active Perception with Passive VLMs]] · [link](https://arxiv.org/abs/2612.03306) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PrimAsm_A_Benchmark_and_Learni|PrimAsm: A Benchmark and Learning Framework for Primitive Geometric Constraint Prediction in CAD Assembly]] · [link](https://arxiv.org/abs/2612.03120) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Object_persistence_under_corre|Object persistence under correlated RGB-D misses: a matched-count study of evidence accumulation]] · [link](https://arxiv.org/abs/2612.04232) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Multi-Agent_Harness_Optimizati|Multi-Agent Harness Optimization Across Node, Edge, and Graph]] · [link](https://arxiv.org/abs/2611.38998) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Mid-JEPA_Learning_Representati|Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition]] · [link](https://arxiv.org/abs/2612.03235) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Measuring_Agentic_Physical_Rea|Measuring Agentic Physical Reasoning]] · [link](https://arxiv.org/abs/2612.03204) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LightMem-Ego_Your_AI_Memory_fo|LightMem-Ego: Your AI Memory for Everyday Life]] · [link](https://arxiv.org/abs/2607.11487) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Learning_over_Imagined_Observa|Learning over Imagined Observations for N-Agent Ad Hoc Teamwork]] · [link](https://arxiv.org/abs/2612.03884) · 📅 Thu, 03 Dec 2026 00:00:00 -0500