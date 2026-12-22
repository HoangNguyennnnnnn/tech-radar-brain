---
type: note
aliases:
- Mobile Manipulation
- MobileRUA
- PRUDENT-Nav
- Hy-Embodied-Apexio-1.0
- C-WARP
- Task Planning
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Agent robot di động và định hướng trong môi trường không gian

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- MobileRUA kết hợp gợi ý không gian, bản đồ TSDF và nguyên mẫu hành động hai tầng, đạt tỷ lệ thành công 42% trên 100 nhiệm vụ BEHAVIOR-1K.
- PRUDENT-Nav tích hợp vòng lặp quyết định có cổng xác thực (VGDL) và bộ nhớ tập hợp hai góc nhìn, tăng tỷ lệ bám sát mục tiêu điều hướng lên 81.65%.
- Hy-Embodied-Apexio-1.0 phân tầng hệ thống thành tầng nhận thức-hành vi luôn bật (always-on) và tầng nhận thức chuyên sâu theo yêu cầu, giảm 74% số lượng token đầu vào.
- C-WARP kết hợp dự đoán độ tin cậy vị trí và mô hình thế giới chiều sâu đơn thị giác để dẫn đường cho robot di động trong khoảng cách xa, vượt baseline 15 điểm phần trăm.
- Phương pháp lập kế hoạch chủ động mới giúp robot quyết định chính xác thời điểm và nội dung cần hỏi hệ thống bên ngoài để giảm bớt độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] với chi phí thấp nhất.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent robot di động và định hướng trong môi trường không gian (chi tiết)|Agent robot di động và định hướng trong môi trường không gian — chi tiết]]

## Nguồn (5)
- [[2026-12-10_radar_When_and_What_to_Query_in_Robo|When and What to Query in Robot Task Planning under Partial Observability]] · [link](https://arxiv.org/abs/2612.14322) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_PRUDENT-Nav_A_Deliberative_Har|PRUDENT-Nav: A Deliberative Harness for Reliable Lifelong Embodied Navigation]] · [link](https://arxiv.org/abs/2612.14496) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_MobileRUA_An_Agent_Framework_f|MobileRUA: An Agent Framework for Household Mobile Manipulation]] · [link](https://arxiv.org/abs/2612.14377) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Hy-Embodied-Apexio-10_Always-O|Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations]] · [link](https://arxiv.org/abs/2612.13810) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_C-WARP_Confidence-Aware_World-|C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots]] · [link](https://arxiv.org/abs/2612.13812) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều hướng và Tác nhân tự hành (Navigation & Agents)]]
- [[Radar — Đánh giá agent robot định vị và thao tác đa dạng]]
- [[Radar — Điều hướng và lập bản đồ cho robot dựa trên thị giác - ngôn ngữ]]
- [[Radar — Thiết bị và giải pháp điều khiển robot chuyên dụng]]
- [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot]]
- [[Radar — Trí tuệ Nhân tạo Tương tác, Robot và Hệ thống Multi-Agent]]