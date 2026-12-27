---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- IMDisBench
- CineGuard
- HiTRI
- Queue Fidelity
- AI Detection
updated: '2026-12-27'
status: draft
source_count: 4
---

# Phát hiện gian lận và xác thực thông tin sai lệch đa phương thức

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- Bộ dữ liệu IMDisBench (10,000 cặp tin tức) chỉ ra các MLLM thường bị đánh lừa bởi tính "mạch lạc" của hình ảnh và văn bản đã qua tinh chỉnh định kiến.
- CineGuard mở rộng (CineFlow++) phát hiện và định vị đoạn vi phạm bản quyền chuyển động máy ảnh (camera motion) trong video sinh bởi AI.
- Tập benchmark HiTRI (388,000+ hình ảnh) cho thấy các bộ phát hiện ảnh AI tổng quát chỉ đạt tối đa 62.9% độ chính xác trên hình ảnh chứa nhiều văn bản quy mô lớn (hợp đồng, hóa đơn).
- Chỉ số Queue Fidelity (QF) phát hiện việc nén mô hình rừng cây (tree ensembles) làm thay đổi tới 52–68% danh sách giao dịch gian lận cần con người kiểm tra.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phát hiện gian lận và xác thực thông tin sai lệch đa phương thức (chi tiết)|Phát hiện gian lận và xác thực thông tin sai lệch đa phương thức — chi tiết]]

## Nguồn (4)
- [[2026-12-19_radar_Coherent_but_Misleading_Benchm|Coherent but Misleading: Benchmarking Harmful Intent Reasoning in Reframed Multimodal News]] · [link](https://arxiv.org/abs/2612.28186) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Beyond_Motion_Style_Similarity|Beyond Motion Style Similarity: Camera Motion Plagiarism Detection and Localization in Generative Videos]] · [link](https://arxiv.org/abs/2612.27918) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_A_Benchmark_for_Detecting_AI-G|A Benchmark for Detecting AI-Generated Text-Rich Images in High-Stakes Applications]] · [link](https://arxiv.org/abs/2612.28031) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Global_Fidelity_Hides_Queue_Ch|Global Fidelity Hides Queue Churn: Evaluating Compressed Tree Ensembles for Retrospective Fraud Review]] · [link](https://arxiv.org/abs/2612.23208) · 📅 Wed, 16 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ xử lý đa phương thức, Diffusion và nhận diện hình ảnh]]
- [[Radar — Ứng dụng LSTM-Autoencoder trong phát hiện gian lận thẻ tín dụng]]