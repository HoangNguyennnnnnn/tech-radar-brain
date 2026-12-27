---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- Diffusion Models
- Flow Matching
- Late Activation
- Diversity Trade-off
- Preference Alignment
updated: '2026-12-27'
status: draft
source_count: 1
---

# Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-09

## Điểm chính

- Tinh chỉnh RL cho mô hình text-to-image flow khiến độ đa dạng ảnh (CLIP diversity) giảm xuống chỉ còn 38% so với mô hình gốc.
- Hiện tượng mất đa dạng (diversity collapse) xảy ra chủ yếu ở những bước khử nhiễu đầu tiên (high-noise steps).
- Kỹ thuật Late Activation bật bộ thích ứng (adapter) muộn hơn ở ngưỡng nhiễu τ, giúp giữ lại 96% phần thưởng RL nhưng tăng 25% độ đa dạng CLIP.
- Phương pháp không cần huấn luyện lại và không tốn thêm chi phí tính toán gọi mô hình.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh (chi tiết)|Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh — chi tiết]]

## Nguồn (1)
- [[2026-12-09_radar_Late_Activation_A_Better_Rewar|Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models]] · [link](https://arxiv.org/abs/2612.02142) · 📅 Wed, 09 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mất ổn định kết hợp thuộc tính trong Diffusion Transformer]]
- [[Radar — Mô hình Sinh Khuếch tán và Tối ưu hoá Sampling]]
- [[Radar — Đánh giá tính đa dạng và độ chính xác của kỹ thuật Multi-Candidate Verbalization]]
- [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm]]
- [[Radar — Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ]]