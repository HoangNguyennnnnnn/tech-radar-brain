---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình]] · 4 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nhóm nghiên cứu đề xuất [[Radar — Đột phá trong kỹ thuật Fine-Tuning, Merging và Chỉnh sửa Trọng số Mô hình|Backward Drifting]], giải pháp căn chỉnh dựa trên đĩa hóa Euler lùi của dòng giản đồ Wasserstein (JKO scheme). Phương pháp này giúp loại bỏ yêu cầu tính toán gradient phần thưởng hoặc huấn luyện đối kháng, duy trì sự ổn định giải mã ngay cả khi kích thước bước lớn, đạt hiệu suất vượt trội trên mô hình sinh ảnh SANA-Sprint.

Về vấn đề quên kiến thức cũ khi tinh chỉnh (forgetting), phân tích hình học tổn thất cục bộ phát hiện ra các hướng bị khuếch đại quá mức (Over-Amplified Directions - OADs). Bằng cách thu nhỏ năng lượng của các hướng OADs về phía trọng số tiền huấn luyện, mô hình phục hồi phần lớn tri thức đã [[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]] với chi phí tổn thất tác vụ hạ nguồn tối thiểu trên cả LoRA và Full Fine-Tuning.

Trong mảng hợp nhất mô hình ([[Radar — Gộp mô hình và fine-tune tiết kiệm tham số|Model Merging]]), phương pháp Policy-Shift-Guided Spectral [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá|Alignment]] (PSA) giải quyết hạn chế của các thuật toán ghép nối hiện tại (vốn làm suy yếu các bước dịch chuyển xác suất của chuyên gia RLVR). PSA chiếu không gian con trọng số dựa trên ma trận Gram có trọng số dịch chuyển chính sách, giúp hợp nhất các chuyên gia Qwen2.5-7B và Qwen3-1.7B RLVR mà không cần huấn luyện lại.

Đặc biệt, nghiên cứu về "Weight-Space Programming" chứng minh mô hình ngôn ngữ GPT-6 Astra có thể đọc và sửa đổi trực tiếp từ 256 đến 768 trọng số của mô hình nền tảng sinh học Cell2Sentence (C2S 14M). Việc chỉnh sửa trực tiếp không qua gradient này đã nâng độ gợi nhớ (recall) của mô hình C2S đối với các loại tế bào chưa từng học (NK, tế bào B, tế bào đuôi nhạn) từ 0 lên mức trung vị 0.787, mở ra hướng đi mới cho việc điều khiển mô hình bằng văn bản chỉ thị.

---

## Nguồn (4)
- [[2026-12-04_radar_Reward_Fine-tuning_of_One-step|Reward Fine-tuning of One-step Generators via Backward Drifting]] · [link](https://arxiv.org/abs/2612.03760) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Not_Intruders_but_Over-Amplifi|Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning]] · [link](https://arxiv.org/abs/2612.03595) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Merging_RLVR-Trained_Experts_v|Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment]] · [link](https://arxiv.org/abs/2612.03299) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Initial_Controlled_Studies_of_|Initial Controlled Studies of Weight Space Programming in Biological Foundation Models]] · [link](https://arxiv.org/abs/2612.02470) · 📅 Thu, 03 Dec 2026 00:00:00 -0500