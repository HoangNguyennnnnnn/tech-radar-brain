---
type: note
aliases:
- Thinking Models
- On-Policy Self-Distillation
- LaLanD
- RWKV-7
- Semantic Irreversibility
- GRID
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- LaLanD kết hợp Masked Diffusion với kiến trúc tuần hoàn RWKV-7 giúp xử lý văn bản ngữ cảnh dài với chi phí tuyến tính $O(K(H+N))$.
- Phương pháp Recentering khắc phục hiện tượng suy giảm hiệu năng và ảo tưởng trích dẫn khi huấn luyện On-Policy Self-Distillation (OPSD) trên các mô hình tư duy (thinking models).
- Khái niệm "Semantic Irreversibility" đo lường chiều thời gian ngữ nghĩa, liên kết trực tiếp khả năng nắm bắt trật tự ngôn ngữ với năng lực suy luận của LLM.
- GRID (Graph Resistance Independent Decoding) áp dụng điện trở hiệu dụng trên đồ thị chú ý multi-hop, giúp tăng tốc decoding 3-10 lần cho [[Radar — Mô hình ngôn ngữ khuếch tán — giải mã song song, chưng cất, lượng tử hoá|Masked Diffusion]] LLM.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM (chi tiết)|Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM — chi tiết]]

## Nguồn (4)
- [[2026-12-05_radar_Solving_One_Problem_with_Anoth|Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling]] · [link](https://arxiv.org/abs/2612.05460) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Shifted_in_Training_Recovered_|Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2612.04920) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Semantic_irreversibility_how_l|Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning]] · [link](https://arxiv.org/abs/2612.05007) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Multi-Hop_Attention_Graph_Samp|Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs]] · [link](https://arxiv.org/abs/2612.06029) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Latent-R1- Suy luận hỗn hợp hiệu quả với mã ẩn rời rạc]]
- [[Radar — Khắc phục độ trễ và suy giảm ngữ cảnh trong Mô hình Ngôn ngữ Đệ quy]]
- [[Radar — Quy trình Huấn luyện và Chưng cất Hậu Huấn luyện cho LLM]]
- [[Radar — Tối ưu hoá Suy luận và Giải mã Dự đoán (Speculative Decoding)]]