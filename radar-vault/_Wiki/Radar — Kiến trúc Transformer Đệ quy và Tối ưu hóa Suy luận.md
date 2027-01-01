---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Dory2.0", "MambaMolt", "Looped Transformers", "SVD State Truncation"]
updated: 2027-01-01
status: draft
source_count: 3
---

# Kiến trúc Transformer Đệ quy và Tối ưu hóa Suy luận

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2027-01-01

## Điểm chính

- Phân tích thực nghiệm chứng minh việc tái sử dụng tham số (looping) trong Transformer không trực tiếp làm ngắn CoT hay tăng độ chính xác; yếu tố quyết định là quy mô tính toán (compute scaling).
- Dory2.0 (4B) áp dụng cơ chế lặp để đạt độ chính xác ngang ngửa mô hình lớn hơn gấp 9 lần.
- MambaMolt dùng phân rã SVD để nén trạng thái lặp trong các mô hình lai Mamba, tiết kiệm bộ nhớ GPU khi phục vụ tải lớn.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc Transformer Đệ quy và Tối ưu hóa Suy luận (chi tiết)|Kiến trúc Transformer Đệ quy và Tối ưu hóa Suy luận — chi tiết]]

## Nguồn (3)
- [[2027-01-01_radar_Does_Looping_Really_Reduce_Cha|Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?]] · [link](https://arxiv.org/abs/2612.45939) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_Dory20_4B_A_Looped_Language_Mo|Dory2.0 4B: A Looped Language Model That Teaches Itself]] · [link](https://arxiv.org/abs/2612.47240) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_MambaMolt_Low-Rank_Recurrent_S|MambaMolt: Low-Rank Recurrent State Truncation with Iterative SVD Update for Memory-Efficient Hybrid Mamba Inference]] · [link](https://arxiv.org/abs/2612.48579) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
