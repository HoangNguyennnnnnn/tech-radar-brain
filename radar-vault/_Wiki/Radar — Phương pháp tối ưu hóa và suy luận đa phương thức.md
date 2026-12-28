---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- VA-SPO
- TIPBO
- Visual Reasoning
- Bayesian Optimization
- TabPFN
- Dynamic Clipping
updated: '2026-12-28'
status: draft
source_count: 2
---

# Phương pháp tối ưu hóa và suy luận đa phương thức

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- VA-SPO loại bỏ giới hạn cắt dốc tĩnh (static clipping) trong RL đa phương thức, thay bằng cơ chế cắt bất đối xứng dựa trên biến động tỷ lệ chính sách ($\sigma_r$).
- VA-SPO mở rộng biên cắt trên cho các ưu thế dương để khuyến khích khám phá bài toán khó và siết chặt biên dưới để loại bỏ chuỗi suy luận sai.
- TIPBO kết hợp mạng TabPFN để cung cấp tín hiệu đạo hàm và trung bình tiên nghiệm cho Gaussian Process (GP), cải thiện tối ưu hóa Bayes số chiều lớn (HDBO).
- Thử nghiệm trên 50 bài toán analytic và 20 bài toán thực tế cho thấy việc đơn giản là mở rộng chiều dài ARD tiên nghiệm (BO-DSP) vẫn cạnh tranh sòng phẳng với các phương pháp HDBO phức tạp.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp tối ưu hóa và suy luận đa phương thức (chi tiết)|Phương pháp tối ưu hóa và suy luận đa phương thức — chi tiết]]

## Nguồn (2)
- [[2026-12-10_radar_Variance-Aware_Sequence_Policy|Variance-Aware Sequence Policy Optimization]] · [link](https://arxiv.org/abs/2612.14253) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_TIPBO_TabPFN-Informed_Priors_f|TIPBO: TabPFN-Informed Priors for High-Dimensional Bayesian Optimization]] · [link](https://arxiv.org/abs/2612.14220) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tối ưu hóa và Học máy (Machine Learning)]]
- [[Radar — Phương pháp học tăng cường và tự cải tiến cho Multi-Turn AI Agent]]
- [[Radar — Học máy và Học tăng cường trong Bài toán Tối ưu]]