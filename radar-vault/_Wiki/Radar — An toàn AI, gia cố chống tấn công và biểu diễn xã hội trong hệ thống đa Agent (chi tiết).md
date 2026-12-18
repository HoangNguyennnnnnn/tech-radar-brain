---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# An toàn AI, gia cố chống tấn công và biểu diễn xã hội trong hệ thống đa Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An toàn AI, gia cố chống tấn công và biểu diễn xã hội trong hệ thống đa Agent]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Khi các [[AI Agent]] liên kết với công cụ ngoài và Guardrail, việc đánh giá an toàn gặp khó khăn do hệ thống không thể tính đạo hàm trực tiếp. Nghiên cứu RL-driven Adversarial Evaluation chứng minh việc thiết lập bài toán đánh giá dưới dạng quyết định chuỗi trong RL cho phép tối ưu hóa chính sách tấn công từ kết quả đầu ra của hệ thống mà không cần gradient của target model. Về mảng suy luận tập thể (multi-agent reasoning), các agent thường có xu hướng ngả theo ý kiến đa số (conformity) dù đa số sai; ReValue giải quyết tình trạng này bằng cách mở một thị trường dự đoán nơi các câu trả lời thiểu số có giá rẻ nhưng trả thưởng cao nếu đúng, giúp khôi phục 53,9% câu trả lời đúng của nhóm thiểu số trên HLE. Về mặt minh bạch nội tại, ORepE giúp phát hiện các hướng tuyến tính biểu diễn ấn tượng xã hội (như tính tốt bụng, năng lực) của mô hình đối với đối tác; việc can thiệp (steering) vào các biểu diễn này chứng minh có khả năng thay đổi hành vi chọn người trợ giúp hoặc làm phá vỡ sự thông đồng ẩn trong các trò chơi chiến thuật.

---

## Nguồn (3)
- [[2026-12-18_radar_Reward_is_All_You_Need_for_Adv|Reward is All You Need for Adversarial Evaluation and Hardening of Agentic AI Systems]] · [link](https://arxiv.org/abs/2612.26283) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_ReValue_Betting_Against_the_Ma|ReValue: Betting Against the Majority in Prediction Markets Reduces Conformity and Improves Multi-Agent Reasoning]] · [link](https://arxiv.org/abs/2612.26870) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Object-side_Representation_Eng|Object-side Representation Engineering: Social Representations and their Function in Large Language Models]] · [link](https://arxiv.org/abs/2612.27167) · 📅 Thu, 17 Dec 2026 00:00:00 -0500