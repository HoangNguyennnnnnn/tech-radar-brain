---
type: note
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-20'
---

# Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM]] · 4 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Nghiên cứu về kiến trúc LLM đang đạt nhiều bước tiến mới trong xử lý suy luận ngữ cảnh dài và tốc độ giải mã:

- **[[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|LaLanD]] (Linear Attention Language Diffusion):** Mô hình kết hợp thuật toán diffusion mặt nạ hấp thụ (absorbing-mask diffusion) với cơ chế tuần hoàn hai chiều của [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|RWKV-7]]. Phiên bản [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|LaLanD]] 1.3B huấn luyện trên 120B token đạt độ hỗn loạn (perplexity) thấp hơn các mô hình Full-Attention MDLM và DiffuMamba trên 5/7 tập dữ liệu, đồng thời duy trì khả năng xử lý chuỗi từ 1K đến 64K token với chi phí tuyến tính.
- **Hiệu chỉnh Recentering cho [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|Thinking Models]]:** Khi áp dụng [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM|On-Policy Self-Distillation]] (OPSD) lên các mô hình có chuỗi suy luận dài (CoT), mô hình học sinh thường bị lệch kích hoạt (activation offset). Kỹ thuật Recentering không cần huấn luyện lại bằng cách trừ đi offset vector tại thời điểm suy luận, giúp giảm 56-75% ảo tưởng tài liệu tham khảo trên Qwen3 và OLMo 3.
- **Chiều thời gian ngữ nghĩa (Semantic Irreversibility):** Các nhà nghiên cứu định nghĩa chỉ số đo lường mức độ ưu tiên của LLM đối với văn bản theo thứ tự gốc so với thứ tự đảo ngược. Chỉ số này tuân theo luật lũy thừa quy mô (power-law scaling) và đồng quy mạnh mẽ với năng lực suy luận của mô hình hơn là loss dự đoán token tiếp theo.
- **Giải mã song song với GRID:** GRID giải quyết hạn chế của các bộ lấy mẫu đồ thị chú ý đơn đơn bước bằng cách tính toán điện trở hiệu dụng (effective resistance) kết nối đa nấc (multi-hop) giữa các vị trí bị ẩn. Kết quả đạt tốc độ giải mã nhanh hơn tới 2 lần so với các thuật toán hiện có trên ParallelBench và tăng tốc 3-10 lần so với giải mã top-1 thông thường.

---

## Nguồn (4)
- [[2026-12-05_radar_Solving_One_Problem_with_Anoth|Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling]] · [link](https://arxiv.org/abs/2612.05460) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Shifted_in_Training_Recovered_|Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation]] · [link](https://arxiv.org/abs/2612.04920) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Semantic_irreversibility_how_l|Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning]] · [link](https://arxiv.org/abs/2612.05007) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Multi-Hop_Attention_Graph_Samp|Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs]] · [link](https://arxiv.org/abs/2612.06029) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ]]