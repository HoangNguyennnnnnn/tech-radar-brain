---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

9 bài arXiv đưa LLM và agent vào các bài toán ngành cụ thể.

- Diễn giải hành vi theo thời gian trong [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|nhà thông minh]] bằng agent LLM chạy cục bộ kèm đồ thị tri thức — giám sát giữ [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] cho người già và người sống một mình. [[2026-12-01_radar_Knowledge_Graph-Guided_Tempora|nguồn]]
- Mô hình ngôn ngữ cục bộ giải thích nguyên nhân (quy trình, thiết bị đo, đường dữ liệu) dựa trên quyết định của bộ phát hiện tất định — tránh LLM nêu sai nguyên nhân hay bịa số đo. [[2026-12-01_radar_Explaining_Process_Instrument_|nguồn]]
- Phân khúc khách hàng và dự đoán mua hàng bằng AI giải thích được trên 10.000 bản ghi mô phỏng: phân khúc không nhất thiết cải thiện dự đoán từng cá nhân. [[2026-12-01_radar_Customer_Segmentation_and_Purc|nguồn]]
- Mô hình ngôn ngữ cộng tác làm lớp trừu tượng ngữ nghĩa zero-shot cho dữ liệu cảm biến [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|IoT]], kiểm chứng qua nhận dạng hoạt động của người. [[2026-11-28_radar_Collaborative_Language_Models_|nguồn]]
- Sports Agent: hệ agent [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tự tiến hoá]] cho phân tích dữ liệu thể thao bằng hội thoại, [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|tiến hoá]] có kiểm soát dựa trên bằng chứng lúc chạy. [[2026-11-27_radar_Sports_Agent_A_Self-Evolving_S|nguồn]]
- LogToPersona: benchmark và cách dự đoán thuộc tính [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|persona]] người dùng từ log hoạt động điện thoại trong một ngày bằng lọc log theo ngữ nghĩa. [[2026-11-27_radar_LogToPersona_New_Benchmark_and|nguồn]]
- Xét lại LoRA toàn trọng số với scaling adapter miền/tác vụ cho hỏi đáp trên báo cáo khoan giếng tiếng Bồ Đào Nha (ít dữ liệu [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]]). [[2026-11-24_radar_Rethinking_Full-Weight_LoRA_wi|nguồn]]
- Chuyển tính tổng quát từ mô hình sang 'người dựng mô hình': agent LLM tự dựng mô hình cho từng tác vụ dự báo và quản lý sức khoẻ thiết bị ([[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|PHM]]) trên benchmark kiểu triển khai. [[2026-11-21_radar_Moving_Generality_from_Model_t|nguồn]]
- GLIDE: dự báo quy nạp có nhận biết sự kiện trên đồ thị [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|logistics]] thay đổi liên tục, cho ghép đơn giao đồ ăn theo yêu cầu. [[2026-11-21_radar_GLIDE_Scalable_and_Event-Aware|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về LLM nhỏ cho [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|tuyển dụng]].

- Hậu huấn luyện đa nhiệm mô hình ngôn ngữ nhỏ cho [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|ghép việc–người]] trên nền tảng [[Radar — Ứng dụng LLM theo ngành — IoT, nhà thông minh, logistics, công nghiệp|tuyển dụng]], từ SFT khởi động tới RL, vì LLM lớn tốn kém và chậm [[2026-12-03_radar_Multi-Task_Post-Training_of_Sm|nguồn]]

## Nguồn (10)
- [[2026-12-03_radar_Multi-Task_Post-Training_of_Sm|Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.04106) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Knowledge_Graph-Guided_Tempora|Knowledge Graph-Guided Temporal Behavior Interpretation with a Local LLM Agent in Smart Homes]] · [link](https://arxiv.org/abs/2611.35363) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Explaining_Process_Instrument_|Explaining Process, Instrument and Data-Path Causes in Plain Language: Local Language Models That Use Detector Decisions]] · [link](https://arxiv.org/abs/2611.35247) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Customer_Segmentation_and_Purc|Customer Segmentation and Purchase Prediction Using Explainable AI]] · [link](https://arxiv.org/abs/2611.35373) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Collaborative_Language_Models_|Collaborative Language Models for Semantic IoT Data Processing: Validation through Zero-Shot Human Activity Recognition]] · [link](https://arxiv.org/abs/2611.33411) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Sports_Agent_A_Self-Evolving_S|Sports Agent: A Self-Evolving System for Conversational Data Analytics]] · [link](https://arxiv.org/abs/2611.33700) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_LogToPersona_New_Benchmark_and|LogToPersona: New Benchmark and Efficient Persona Prediction through Semantic Log Filtering]] · [link](https://arxiv.org/abs/2611.33510) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Rethinking_Full-Weight_LoRA_wi|Rethinking Full-Weight LoRA with Domain and Task Adapter Scaling for Question Answering over Portuguese Well Drilling Reports]] · [link](https://arxiv.org/abs/2611.26833) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Moving_Generality_from_Model_t|Moving Generality from Model to Modeler: LLM Agents for PHM on a Deployment-Style Benchmark]] · [link](https://arxiv.org/abs/2611.25252) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_GLIDE_Scalable_and_Event-Aware|GLIDE: Scalable and Event-Aware Inductive Forecasting over Evolving Logistics Graphs]] · [link](https://arxiv.org/abs/2611.23942) · 📅 Fri, 20 Nov 2026 00:00:00 -0500