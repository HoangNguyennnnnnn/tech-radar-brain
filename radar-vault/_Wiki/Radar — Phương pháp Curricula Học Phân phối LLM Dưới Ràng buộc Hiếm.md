---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["Distributional Policy Gradient", "DPG-Step-Threshold", "DPG-Step-Moment", "Rare Constraints", "Curriculum Strategy"]
updated: 2026-12-18
status: draft
source_count: 1
---

# Phương pháp Curricula Học Phân phối LLM Dưới Ràng buộc Hiếm

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Giải quyết bài toán ép buộc mô hình ngôn ngữ tuân thủ các ràng buộc cực hiếm (tỷ lệ thỏa mãn gốc xuống tới $10^{-6}$) mà vẫn giữ nguyên phân phối ban đầu.
- Phương pháp Distributional Policy Gradient (DPG) truyền thống thất bại do thiếu tín hiệu thưởng khi mô hình hiếm khi sinh ra mẫu thỏa mãn.
- Đề xuất chiến lược giáo trình (curriculum strategy) dựa trên phân vị (quantile), tạo ra chuỗi mục tiêu trung gian dễ hơn được nâng cấp thích ứng.
- Hai biến thể DPG-Step-Threshold và DPG-Step-Moment ngăn chặn hoàn toàn sự sụp đổ mô hình (model collapse) và giảm biến động do khởi tạo seed.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp Curricula Học Phân phối LLM Dưới Ràng buộc Hiếm (chi tiết)|Phương pháp Curricula Học Phân phối LLM Dưới Ràng buộc Hiếm — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_Climbing_the_Ladder_Quantile-b|Climbing the Ladder: Quantile-based Curricula for the Distributional Approximation of LLMs under Rare Constraints]] · [link](https://arxiv.org/abs/2612.26885) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
