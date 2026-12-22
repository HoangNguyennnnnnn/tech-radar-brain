---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-summary]
aliases: ["Glassbox", "Linear Probe", "Model Internals", "Internal Activations", "Error Detection", "DeepSeek-V4-Pro"]
updated: 2026-12-22
status: draft
source_count: 1
---

# Công cụ Glassbox phát hiện lỗi suy luận qua tín hiệu nội tại của mô hình nhỏ

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- Glassbox là công cụ dự đoán tính đúng đắn của câu trả lời bằng cách "đọc" các kích hoạt nội tại (internal activations) của một mô hình đọc nguồn mở nhỏ.
- Dùng kỹ thuật linear probe trên cơ chế chú ý (attention heads) của Qwen3.5-9B đạt AUROC 0.824 trong việc phát hiện câu trả lời sai từ mô hình GPT đen (black-box), vượt trội hơn phương pháp dùng LLM làm giám khảo (0.789).
- Phát hiện các neuron MLP riêng lẻ cũng mang tín hiệu báo lỗi mạnh mẽ; probe trên chỉ 5 neuron MLP của Llama-3.1-8B-Instruct đạt AUROC 0.765 trên bộ dữ liệu Omni-MATH mà không cần huấn luyện lại.
- Tích hợp Glassbox để gán trọng số cho các đáp án lấy mẫu từ DeepSeek-V4-Pro dựa trên xác suất chính xác dự đoán.
- Cho phép dừng sớm quy trình lấy mẫu khi đáp án dẫn đầu đạt khoảng cách an toàn so với đáp án kế tiếp.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công cụ Glassbox phát hiện lỗi suy luận qua tín hiệu nội tại của mô hình nhỏ (chi tiết)|Công cụ Glassbox phát hiện lỗi suy luận qua tín hiệu nội tại của mô hình nhỏ — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Glassbox_for_a_Black_Box_Probi|Glassbox for a Black Box: Probing Small LLMs' Internal Signals for Better Verification and Reasoning]] · [link](https://arxiv.org/abs/2612.29452) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
