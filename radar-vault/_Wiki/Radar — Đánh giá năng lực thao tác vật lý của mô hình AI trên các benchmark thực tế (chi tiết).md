---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế]] · 5 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Đánh giá năng lực tương tác vật lý thực tế của AI là thách thức lớn khi đa số benchmark hiện nay đơn giản hóa môi trường. [[Radar — Đánh giá năng lực thao tác vật lý của mô hình AI trên các benchmark thực tế|Toy Challenge]] kiểm thử 10 mô hình tiên tiến qua 107 trò chơi trí tuệ trẻ em: hiệu năng giảm thảm hại từ mức 100% (nhận dạng tĩnh L1) xuống dưới 15% đối với 6/10 mô hình ở mức độ suy luận quy luật qua phản hồi (L4). RoboRookie tập trung vào bài toán thao tác bàn đôi tìm kiếm vật thể bị che khuất với số lượng không xác định (K ≥ 0); kết quả cho thấy các mô hình multimodal gặp bế tắc lớn ở khả năng định vị 3D và tự kiểm chứng. Để phản ánh chính xác thực tế, RUABench (73 kịch bản động) và LIBERO-Belt (thao tác trên băng chuyền chuyển động) gắn thời gian mô phỏng vật lý với độ trễ suy luận thực tế (wall-clock latency). Kết quả từ LIBERO-Belt chỉ ra rằng việc bổ sung khung hình thứ hai ($2$-frame) cùng kỹ thuật vi phân kênh ảnh ($\pi_{\Delta}$) giúp mô hình vượt 13,7 điểm so với các baseline VLA, đồng thời khẳng định chưa có mô hình nào tổng quát hóa tốt vượt xa phạm vi tốc độ băng chuyền đã huấn luyện. Ngoài ra, RoboQuiz 1.0 xác nhận việc phán đoán đúng tác vụ không đảm bảo robot sẽ thi công thành công trên phần cứng thực tế.

---

## Nguồn (5)
- [[2026-12-18_radar_Toy_Challenge_How_Well_Have_Vi|Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities?]] · [link](https://arxiv.org/abs/2612.26079) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RoboRookie_Benchmarking_Embodi|RoboRookie: Benchmarking Embodied Manipulation in Realistic Hidden-State Search Tasks]] · [link](https://arxiv.org/abs/2612.26252) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RoboQuiz_10_Towards_General_Ph|RoboQuiz 1.0: Towards General Physical Agents]] · [link](https://arxiv.org/abs/2612.25717) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RUABench_A_Real-Time_Dynamic_M|RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.25287) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_LIBERO-Belt_Benchmarking_Visio|LIBERO-Belt: Benchmarking Vision-Language-Action Models When the World Keeps Moving]] · [link](https://arxiv.org/abs/2612.25945) · 📅 Thu, 17 Dec 2026 00:00:00 -0500