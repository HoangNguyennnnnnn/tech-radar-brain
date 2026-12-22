---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- NOVA
- Darwinian Training
- Noisy Labels
- Neural Networks
- Dynamic Programming
updated: '2026-12-22'
status: draft
source_count: 2
---

# Kỹ thuật huấn luyện học máy với nhãn nhiễu

> 🔬 Nghiên cứu · 2 nguồn · 🗓 🆕 Mới 2026-12-10

## Điểm chính

- Các mạng thần kinh sâu có xu hướng ghi nhớ nhãn nhiễu trong quá trình huấn luyện, làm giảm khả năng tổng quát hóa.
- Khung NOVA thực hiện kiểm tra hiệu ứng học sớm (early-learning effect) ở cấp độ vi mô (neuron/channel) thay vì chỉ ở đầu ra phân loại.
- NOVA sử dụng chiến lược lập trình động phân cấp để phân bổ chỉ tiêu chọn mẫu sạch và loại bỏ mẫu nhiễu.
- Phương pháp Darwinian Training đánh giá "độ thích nghi" của từng mẫu dựa trên lịch sử huấn luyện để điều chỉnh trọng số tổn thất một cách liên tục.
- Darwinian Training giữ lại tất cả các mẫu với trọng số dương mà không cần dữ liệu kiểm định sạch hay mạng phụ trợ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật huấn luyện học máy với nhãn nhiễu (chi tiết)|Kỹ thuật huấn luyện học máy với nhãn nhiễu — chi tiết]]

## Nguồn (2)
- [[2026-12-10_radar_NOVA_Neural_Observation_for_In|NOVA: Neural Observation for Informative-Redundant View Auditing in Learning with Noisy Labels]] · [link](https://arxiv.org/abs/2612.14176) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Darwinian_Training_History-Dep|Darwinian Training: History-Dependent Soft Reweighting for Learning with Noisy Labels]] · [link](https://arxiv.org/abs/2612.13761) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung SafeDarwin tiến hóa bộ nhớ an toàn ngữ cảnh cho VLM]]