---
type: note
aliases:
- Grokking
- Generative Curriculum Learning
- Critical Sequence Length
- Transformer
- Hybrid Models
- Olmo Hybrid
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-23'
---

# Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM

> 🔬 Nghiên cứu · 5 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Hiện tượng "Grokking" được xác định là trạng thái huấn luyện thông thường khi mô hình có độ trùng lặp quan hệ cao và dung lượng (capacity) đủ lớn.
- Generative Curriculum Learning sử dụng dữ liệu tổng hợp được tạo theo lộ trình độ khó tăng dần (ví dụ toán lớp 1–7), cải thiện 3–6 điểm % trên GSM8K và MATH-500.
- Chiều dài chuỗi giới hạn (Critical Sequence Length - $S^*$) xác định điểm mà việc tăng chiều dài chuỗi không còn giúp giảm nhiễu độ dốc (gradient noise).
- Phân tích ở cấp độ token giữa [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|Olmo]] 3 (Transformer) và Olmo Hybrid cho thấy mô hình lai giảm loss tốt hơn ở các từ nội dung mở (open-class content words), trong khi [[Radar — Cơ chế tiền huấn luyện dữ liệu AI viết lại (Synthetic Rewriting)|Transformer]] tốt hơn ở khớp ngoặc cú pháp.
- Reference-Calibrated [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|Unlearning]] áp dụng mô hình tham chiếu proxy LoRA để ngăn chặn hiện tượng [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] quá đà (distributional overshoot) khi loại bỏ dữ liệu khỏi LLM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM (chi tiết)|Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM — chi tiết]]

## Nguồn (5)
- [[2026-12-04_radar_How_Far_Should_Unlearning_Go_R|How Far Should Unlearning Go? Reference-Calibrated LLM Unlearning with Retain-Only Proxies]] · [link](https://arxiv.org/abs/2612.03711) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Grokking_Is_a_High-Overlap_Hig|Grokking Is a High-Overlap, High-Capacity Regime of Ordinary Training]] · [link](https://arxiv.org/abs/2612.03180) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Generative_Curriculum_Learning|Generative Curriculum Learning]] · [link](https://arxiv.org/abs/2612.04319) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Critical_Sequence_Length_A_Not|Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction]] · [link](https://arxiv.org/abs/2612.03183) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Comparing_Transformers_and_Hyb|Comparing Transformers and Hybrid Models at the Token Level]] · [link](https://arxiv.org/abs/2606.20936) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khắc phục độ trễ và suy giảm ngữ cảnh trong Mô hình Ngôn ngữ Đệ quy]]
- [[Radar — Tối ưu hóa LLM gia sư dựa trên mô hình phản hồi học sinh thực tế]]
- [[Radar — Tinh chỉnh và Căn chỉnh Mô hình Ngôn ngữ lớn bằng Học tăng cường]]