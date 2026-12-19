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
updated: '2026-12-19'
status: draft
source_count: 4
---

# Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- Kiến trúc Final-Loop Mixture chạy song song vòng lặp cuối của Looped LM, giảm 14–29% thời gian tạo mỗi token so với việc tăng độ sâu lặp.
- Hybrid-Recast chuyển đổi Qwen3-8B thành mô hình lai GQA-Mamba2, giảm 35,0% đến 45,7% dung lượng bộ nhớ cache ở ngữ cảnh 1.024–8.192 token.
- Dominant-Beacon Orthogonal Preemption nhúng các chương trình liên tục/định hình vào các expert "lạnh" của mô hình MoE mà không thay đổi hình dạng tensor hay độ chính xác suy luận cơ bản.
- Nghiên cứu giới hạn kiến trúc chỉ ra cắt giảm đầu chú ý làm mô hình LLM suy giảm khả năng hiểu câu phức tạp, thể hiện đặc tính giống bộ nhớ làm việc của con người.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ (chi tiết)|Nâng cấp Kiến trúc Mô hình và Nhúng Thuật toán vào Trọng số Mô hình Ngôn ngữ — chi tiết]]

## Nguồn (4)
- [[2026-12-05_radar_Loop_Deeper_or_Branch_Wider_Fi|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]] · [link](https://arxiv.org/abs/2612.04683) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Hybrid-Recast_Converting_Qwen3|Hybrid-Recast: Converting Qwen3 to a GQA-Mamba2 Hybrid]] · [link](https://arxiv.org/abs/2612.04818) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Compiling_Deterministic_and_Co|Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights]] · [link](https://arxiv.org/abs/2612.04520) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Architectural_Limits_on_Workin|Architectural Limits on Working Memory Make LLMs More Human-Like]] · [link](https://arxiv.org/abs/2612.04579) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa suy luận và Hiệu năng mô hình]]
- [[Radar — Mô hình looped và recurrent-depth — lặp lớp để suy luận nhiều hơn mỗi token (chi tiết)]]
- [[Radar — Kỹ thuật Tối ưu Thuật toán, Hợp nhất Mô hình và Giải mã Tri thức (LLM]]
- [[Radar — Tối ưu hóa kiến trúc và tăng tốc suy luận cho mô hình lớn]]