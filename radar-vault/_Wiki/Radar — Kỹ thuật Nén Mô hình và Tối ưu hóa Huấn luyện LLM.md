---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- DUCK
- WaMod
- Residual Geometry Quantization
- Experience Updater
- SAM
- Reinforced Neural Processes
updated: '2026-12-21'
status: draft
source_count: 6
---

# Kỹ thuật Nén Mô hình và Tối ưu hóa Huấn luyện LLM

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-17

## Điểm chính

- Phương pháp DUCK cắt giảm lan truyền ngược qua các khối dữ liệu, giữ bộ nhớ kích hoạt hằng số $O(1)$ trong LLM thời gian tuyến tính.
- Khung WaMod điều chuyển đại diện thị giác thành các cập nhật Low-Rank có cấu trúc cho bộ mã hóa văn bản của VLM.
- Phân tích Residual Geometry phát hiện lỗi ẩn trong mô hình nén 4-bit và gợi ý mục tiêu hiệu chỉnh dựa trên đồ thị residual.
- Thuật toán UN-SGD duy trì khả năng gia tốc tối ưu của Sharpness-Aware Minimization (SAM) nhưng chỉ mất 1 lần tính gradient mỗi bước.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kỹ thuật Nén Mô hình và Tối ưu hóa Huấn luyện LLM (chi tiết)|Kỹ thuật Nén Mô hình và Tối ưu hóa Huấn luyện LLM — chi tiết]]

## Nguồn (6)
- [[2026-12-17_radar_WAVe_Weight-Aware_Visual_Adapt|WAVe: Weight-Aware Visual Adaptation for Vision-Language Models]] · [link](https://arxiv.org/abs/2612.23630) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Residual_Geometry_as_a_Diagnos|Residual Geometry as a Diagnostic for Hidden Failure Modes in Fast Language Model Compression]] · [link](https://arxiv.org/abs/2612.23595) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Meta-Learning_Adaptations_for_|Meta-Learning Adaptations for Pretrained Language Models]] · [link](https://arxiv.org/abs/2612.23287) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_How_Far_Must_Gradients_Travel_|How Far Must Gradients Travel in Fast-Weight Language Models?]] · [link](https://arxiv.org/abs/2612.23341) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Understanding_and_Enhancing_th|Understanding and Enhancing the Phase-Dependent Acceleration of SAM]] · [link](https://arxiv.org/abs/2612.23798) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Reinforced_Neural_Processes_Le|Reinforced Neural Processes: Learning Memory Policies for Efficient Sequential Prediction]] · [link](https://arxiv.org/abs/2612.23780) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật Định lượng và Nén Trọng số Mô hình AI]]
- [[Radar — Tối ưu hóa và Nén kiến trúc Mô hình Học sâu]]
- [[Radar — Các nghiên cứu tối ưu hóa, nén và kiến trúc kỹ thuật của mô hình ngôn ngữ lớn (L]]