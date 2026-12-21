---
type: note
aliases:
- tấn công đối kháng
- VLM
- xác minh khuôn mặt
- presentation attack
- nén mô hình
- miếng dán đối kháng
- xe tự hành
- RAFT
- Depth-Anything-v2
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-21'
---

# Tấn công đối kháng lên mô hình thị giác và sinh trắc khuôn mặt

> ⚠️ Vấn đề · 8 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Vấn đề

- Một miếng dán in đặt trên đường có thể làm hỏng cùng lúc ước lượng chuyển động, độ sâu và phân đoạn của hệ nhận thức xe dùng camera [[2026-12-03_radar_Investigating_the_Robustness_o|nguồn]]. · 🗓 2026-12-04

## Điểm chính

- Tấn công chuyển giao lên VLM hộp đen được tăng tốc nhờ khởi tạo khấu hao, bớt hàng trăm bước tối ưu cho mỗi cặp ảnh [[2026-11-27_radar_Beyond_Random_Starts_Amortized|nguồn]]; điều khiển mật độ giúp tấn công thưa chuyển giao tốt hơn [[2026-11-21_radar_Density_Feedback_Control_for_T|nguồn]].
- Sinh trắc khuôn mặt: khảo sát tấn công và phòng thủ cho xác minh khuôn mặt [[2026-11-27_radar_A_comprehensive_survey_of_deep|nguồn]]; benchmark phát hiện giả mạo ở tầm xa 1–100 m cho biên giới, sân bay [[2026-11-21_radar_Long-Range_Video_Presentation_|nguồn]].
- Nén mô hình [[2026-11-21_radar_Model_Compression_vs_Adversari|nguồn]] và giảm [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] [[2026-11-21_radar_On_the_Impact_of_Feature_Reduc|nguồn]] đều làm thay đổi độ bền đối kháng.
- Phòng thủ: bộ kiểm riêng học theo 'chữ ký' phát hiện ví dụ đối kháng thích ứng mà không sửa bộ phân loại gốc [[2026-11-21_radar_Learning_to_Verify_Signature-G|nguồn]].
- Miếng dán tối ưu trong không gian latent của mô hình khuếch tán, trông tự nhiên và in được, phá cùng lúc RAFT, Depth-Anything-v2 và PSPNet; demo bằng xe robot [[2026-12-03_radar_Investigating_the_Robustness_o|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tấn công đối kháng lên mô hình thị giác và sinh trắc khuôn mặt (chi tiết)|Tấn công đối kháng lên mô hình thị giác và sinh trắc khuôn mặt — chi tiết]]

## Nguồn (8)
- [[2026-12-03_radar_Investigating_the_Robustness_o|Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch]] · [link](https://arxiv.org/abs/2612.02676) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Beyond_Random_Starts_Amortized|Beyond Random Starts: Amortized Initialization for Adversarial Attacks on Vision-Language Models]] · [link](https://arxiv.org/abs/2611.33414) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_comprehensive_survey_of_deep|A comprehensive survey of deep face verification systems adversarial attacks and defense strategies]] · [link](https://arxiv.org/abs/2611.33231) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_On_the_Impact_of_Feature_Reduc|On the Impact of Feature Reduction Techniques on Adversarial Attacks]] · [link](https://arxiv.org/abs/2611.25004) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Model_Compression_vs_Adversari|Model Compression vs. Adversarial Robustness: An Empirical Study on Language Models for Code]] · [link](https://arxiv.org/abs/2508.03949) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Long-Range_Video_Presentation_|Long-Range Video Presentation Attack Detection: A Three-Class Benchmark Across 1-100 m and Two Sensor Types]] · [link](https://arxiv.org/abs/2611.25108) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Learning_to_Verify_Signature-G|Learning to Verify: Signature-Guided Training for Adaptive Adversarial Detection]] · [link](https://arxiv.org/abs/2611.25271) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Density_Feedback_Control_for_T|Density Feedback Control for Transferability of Generative Sparse Adversarial Attacks]] · [link](https://arxiv.org/abs/2611.25001) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hạn chế và Rủi ro Nhận thức trong Mô hình AI]]