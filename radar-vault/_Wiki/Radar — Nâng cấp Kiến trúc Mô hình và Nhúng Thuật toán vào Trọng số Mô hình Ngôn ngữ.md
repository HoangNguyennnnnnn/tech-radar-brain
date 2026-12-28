---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Looped LLM
- Hybrid-Recast
- Qwen3
- Mamba2
- MoE Cold Experts
- Working Memory
- FlexNM
- Context Parallelism
- Hebbian Update
- Graph-Looped Transformer
updated: '2026-12-28'
status: draft
source_count: 10
---

# Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-20

## Điểm chính

- FlexNM đề xuất khung hai mặt phẳng thưa bổ sung để phân bổ dung lượng thưa N:M toàn cục cho nén LLM mà không cần huấn luyện lại.
- Chuẩn hóa 7 điều kiện đúng đắn để kết hợp các sơ đồ Song song ngữ cảnh (Context Parallelism - CP) phục vụ huấn luyện LLM chuỗi 1 triệu token.
- Mô hình Masked Diffusion (LLaDA) chứng minh khả năng kháng lỗi học đường tắt (shortcut learning) tốt hơn kiến trúc GPT ở kích thước nhỏ.
- Cập nhật Hebbian tại thời điểm suy luận (Inference-time associative learning) giúp Qwen2.5-1.5B ghi nhớ 98.4% sự kiện mới mà không cần lan truyền ngược (backpropagation).
- Graph-Looped Transformer (GLT) sắp xếp các block decoder thành đồ thị đầy đủ, giảm từ 0.14 - 0.16 nats loss so với baseline ở cùng ngân sách token.
- Phương pháp Coordinate Mortality kiểm soát trôi dạt ưu tiên (preference drift) ở cấp tọa độ trong quá trình học liên tục (continual learning).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ (chi tiết)|Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (10)
- [[2026-12-19_radar_FlexNM_Adaptive_Sparse_Planes_|FlexNM: Adaptive Sparse Planes for Semi-structured LLM Compression]] · [link](https://arxiv.org/abs/2612.28182) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Composable_and_Exact_Context_P|Composable and Exact Context Parallelism for Million-Token LLM Training]] · [link](https://arxiv.org/abs/2612.28227) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Auxiliary_Tasks_for_Mitigating|Auxiliary Tasks for Mitigating Shortcut Learning in Autoregressive and Diffusion Language Models]] · [link](https://arxiv.org/abs/2612.26432) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_How_Far_Can_Associative_Learni|How Far Can Associative Learning Take a Pretrained Language Model?]] · [link](https://arxiv.org/abs/2612.23547) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Graph-Looped_Transformer|Graph-Looped Transformer]] · [link](https://arxiv.org/abs/2612.23876) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Global_Geometry_Hides_Local_Co|Global Geometry Hides Local Conflict: Coordinate-Level Control of Preference Drift Under Continual Learning]] · [link](https://arxiv.org/abs/2612.23314) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Loop_Deeper_or_Branch_Wider_Fi|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]] · [link](https://arxiv.org/abs/2612.04683) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Hybrid-Recast_Converting_Qwen3|Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid]] · [link](https://arxiv.org/abs/2612.04818) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Compiling_Deterministic_and_Co|Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights]] · [link](https://arxiv.org/abs/2612.04520) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Architectural_Limits_on_Workin|Architectural Limits on Working Memory Make LLMs More Human-Like]] · [link](https://arxiv.org/abs/2612.04579) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kiến trúc và Hiệu năng Mô hình Ngôn ngữ (LLM)]]
- [[Radar — Tối ưu hóa thời gian suy luận của LLM thông qua bài thi nhóm (Multi-Question]]
- [[Radar — Tối ưu suy luận, tự điều chỉnh và quản lý độ bất định của LLM]]
- [[Radar — Đổi mới trong Tối ưu hóa Chuỗi Suy luận và Mô hình Diffusion LLM (chi tiết)]]
- [[Radar — Tối ưu hóa và Mô hình AI chuyên biệt]]