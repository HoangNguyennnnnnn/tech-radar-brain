---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Toy Challenge
- RoboRookie
- RoboQuiz 1.0
- RUABench
- LIBERO-Belt
- Vision-Language-Action
updated: '2026-12-21'
status: draft
source_count: 5
---

# Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Các mô hình AI suy luận hình ảnh tiên tiến sụt giảm hiệu năng nghiêm trọng khi chuyển từ nhận thức tĩnh sang chủ động khám phá và thao tác vật lý (GPT-6.2 Astra giảm từ 100% ở mức nhận thức xuống 60,5% ở mức rút ra quy luật). · 🗓 2026-12-18
- Phần lớn benchmark hiện tại bỏ qua độ trễ tính toán thực tế (wall-clock latency) và giả định môi trường tĩnh, dẫn đến robot thất bại khi đưa vào môi trường chuyển động liên tục (như băng chuyền) hoặc vật thể bị che khuất. · 🗓 2026-12-18

## Điểm chính

- Toy Challenge (107 tác vụ trò chơi) chỉ ra điểm nghẽn cốt lõi của các mô hình AI nằm ở vòng lặp nhận thức - hành động chủ động (Information Acquisition).
- RoboRookie đánh giá thao tác hai tay trong kịch bản ẩn trạng thái và tự dừng, ghi nhận 50% mô hình thất bại hoàn toàn ở chế độ chỉ dùng ảnh RGB.
- RUABench và LIBERO-Belt đưa độ trễ thời gian thực vào quy trình đánh giá, cho thấy chi phí suy luận làm thay đổi hoàn toàn thứ hạng của các mô hình VLA.
- Bổ sung khung hình thứ hai (2-frame) và tối ưu đường truyền ($\pi_{\Delta}$) giúp mô hình VLA dẫn đầu trên kịch bản băng chuyền chuyển động LIBERO-Belt.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế (chi tiết)|Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế — chi tiết]]

## Nguồn (5)
- [[2026-12-18_radar_Toy_Challenge_How_Well_Have_Vi|Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities?]] · [link](https://arxiv.org/abs/2612.26079) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RoboRookie_Benchmarking_Embodi|RoboRookie: Benchmarking Embodied Manipulation in Realistic Hidden-State Search Tasks]] · [link](https://arxiv.org/abs/2612.26252) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RoboQuiz_10_Towards_General_Ph|RoboQuiz 1.0: Towards General Physical Agents]] · [link](https://arxiv.org/abs/2612.25717) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RUABench_A_Real-Time_Dynamic_M|RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.25287) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_LIBERO-Belt_Benchmarking_Visio|LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving]] · [link](https://arxiv.org/abs/2612.25945) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá khả năng suy luận vật lý của mô hình ngôn ngữ lớn]]
- [[Radar — Hạn chế Vật lý Trong Thao tác Robot Khi Xảy ra Tắc nghẽn Trống không]]
- [[Radar — Robot thao tác và lập kế hoạch vật lý dựa trên mô hình VLA]]
- [[Radar — Đánh giá Năng lực AI Agent trong Nghiên cứu Thí nghiệm Vật lý]]