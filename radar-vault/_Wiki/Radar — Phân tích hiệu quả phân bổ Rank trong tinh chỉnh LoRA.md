---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- LoRA Rank Allocation
- TSDLoRA
- Dynamic LoRA
- Uniform Rank
- Parameter Budget
updated: '2026-12-29'
status: draft
source_count: 1
---

# Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- Khảo sát giả định cho rằng việc phân bổ hạng (rank) linh hoạt theo tầm quan trọng của từng lớp sẽ tốt hơn gán rank đều (uniform rank) trong LoRA.
- Thử nghiệm phương pháp TSDLoRA (trộn tín hiệu chú ý, norm gradient và rollout để phân bổ rank) trên 8 bài toán suy luận và 3 mô hình từ 1B-1.5B tham số.
- Kết quả: Phân bổ rank tìm kiếm linh hoạt kém chính xác hơn gán rank đều ở 22/24 cặp thử nghiệm (thấp hơn trung bình 2.23 điểm).
- Việc gán rank 4 đều cho tất cả các ma trận chú ý cho kết quả tốt hơn phân bổ linh hoạt phức tạp dù số lượng tham số bằng nhau.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA (chi tiết)|Phân tích hiệu quả phân bổ Rank trong tinh chỉnh LoRA — chi tiết]]

## Nguồn (1)
- [[2026-12-15_radar_LoRA_Rank_Allocation_from_a_Se|LoRA Rank Allocation from a Searched Mixture of Three Layer Signals Gives No Gain over Uniform Rank: A Controlled Study]] · [link](https://arxiv.org/abs/2612.18087) · 📅 Mon, 14 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán]]
- [[Radar — Phân tích hiệu năng và hạn chế của các phương pháp sinh tham số LoRA]]
- [[Radar — Tăng tốc suy luận LLM với phương pháp suy đoán nội tại SoloSpec]]
- [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận]]