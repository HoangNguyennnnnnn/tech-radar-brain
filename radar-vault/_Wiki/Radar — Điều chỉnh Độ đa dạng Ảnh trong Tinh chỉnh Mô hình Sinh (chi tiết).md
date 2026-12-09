---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-09
status: draft
source_count: 1
---

# Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh]] · 1 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Căn chỉnh mô hình sinh hình ảnh bằng học tăng cường (RL) giúp nâng cao chất lượng ảnh thẩm mỹ nhưng thường dẫn đến hiện tượng suy giảm độ phong phú bố cục: các hình ảnh sinh ra cho cùng một prompt dễ bị rập khuôn. Bài báo phát hiện ra sự bất đối xứng quan trọng: các bước khử nhiễu ban đầu ở mức nhiễu cao là nơi bộ thích ứng định hướng toàn bộ hạt giống (seed) về cùng một bố cục, trong khi các bước sau hoàn toàn có thể phục hồi lại chất lượng từ mô hình gốc. Kỹ thuật Late Activation được đề xuất nhằm cho phép mô hình gốc thực hiện dựng bố cục ban đầu, sau đó mới chuyển giao cho bộ thích ứng điều chỉnh ở ngưỡng nhiễu τ. Kỹ thuật này đạt sự cân bằng tối ưu giữa phần thưởng thẩm mỹ và độ đa dạng hình ảnh mà không cần tốn chi phí huấn luyện lại mô hình.

## Nguồn (1)
- [[2026-12-09_radar_Late_Activation_A_Better_Rewar|Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models]] · [link](https://arxiv.org/abs/2612.02142) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
