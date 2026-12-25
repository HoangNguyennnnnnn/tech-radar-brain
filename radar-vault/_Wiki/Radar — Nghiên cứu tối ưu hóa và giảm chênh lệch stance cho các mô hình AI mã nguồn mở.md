---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- ufakzeka-2
- LarsAI
- Nested-MoE
- Qwen
- Debiasing
updated: '2026-12-25'
status: draft
source_count: 3
---

# Nghiên cứu tối ưu hóa và giảm chênh lệch stance cho các mô hình AI mã nguồn mở

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-12-25

## Điểm chính

- Xuất bản mô hình tiếng Thổ Nhĩ Kỳ `ufakzeka-2` (1.5B) tinh chỉnh từ Qwen3.5, cải thiện vượt bậc điểm chuẩn TurkishMMLU (50,6 so với 41,9) nhưng chấp nhận giảm năng lực tiếng Anh và viết mã.
- Giới thiệu phương pháp LarsAI (trên Qwen4-35B-A3B) giúp triệt tiêu 85-89% thiên vị quan điểm (stance bias) và sự né tránh trả lời trên mô hình MoE đa ngôn ngữ mà không làm hỏng rào chắn an toàn hay năng lực gọi công cụ.
- Đề xuất khung Nested-MoE biến một mô hình MoE đã huấn luyện thành một họ các mô hình nhỏ lồng nhau, giúp cắt giảm dung lượng bộ nhớ từ 10-36% mà vẫn duy trì 97% độ chính xác gốc.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nghiên cứu tối ưu hóa và giảm chênh lệch stance cho các mô hình AI mã nguồn mở (chi tiết)|Nghiên cứu tối ưu hóa và giảm chênh lệch stance cho các mô hình AI mã nguồn mở — chi tiết]]

## Nguồn (3)
- [[2026-12-25_radar_ufakzeka-2_Building_and_Evalua|ufakzeka-2: Building and Evaluating a 1.5B-Parameter Turkish-First Language Model]] · [link](https://arxiv.org/abs/2612.39131) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Production_Debiasing_of_Open_M|Production Debiasing of Open Multilingual MoE Models: Same-Base Distillation, Orthogonal Merging, and Safety Recovery]] · [link](https://arxiv.org/abs/2612.39059) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-25_radar_Nested-MoE_Learning_a_Model_Fa|Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE]] · [link](https://arxiv.org/abs/2612.37744) · 📅 2026-12-23T00:00:00.000Z

## Liên quan
- [[Radar — Bản địa hoá Tri thức Văn hoá Cho Mô hình Ngôn ngữ Nhỏ]]