---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-21
status: draft
source_count: 5
---

# Mô hình thế giới và học chính sách ẩn cho robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình thế giới và học chính sách ẩn cho robot]] · 5 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Các mô hình thế giới (World Models) đang chuyển hướng mạnh sang việc tối ưu hóa chi phí tính toán và nâng cao khả năng suy luận:
- **Học trong không gian ẩn:** Cosmos-Latent-Policy loại bỏ công đoạn sinh video lặp lại bằng cách đưa các lệnh điều khiển qua một cổng ẩn (latent gateway) 1M tham số kết nối trực tiếp với nền tảng Cosmos3-Nano, đạt tỷ lệ thành công 88.1% trên LIBERO-Plus.
- **Cấu trúc dữ liệu tối ưu RL:** KeyTree giải quyết vấn đề chi phí cập nhật trong mô hình thế giới bằng cách nhóm các chuỗi tự hồi quy thành cây tiền tố (prefix tree) tại các mốc thời điểm vật lý quan trọng, dùng chung KV-cache và giúp tỷ lệ thành công của robot thực tăng từ 40.0% lên 65.0%.
- **Mô hình thưởng tổng quát:** Robotic Reward-R1 sử dụng GRPO để tự suy luận chuỗi logic trước khi chấm điểm tiến độ 5 cấp độ, hoạt động hiệu quả vượt trội so với các bộ phân loại được huấn luyện nội vùng (in-domain).
- **Lập kế hoạch mục tiêu phụ:** TP-WM vượt qua hạn chế của mô hình thế giới tầm ngắn bằng cách liên tục tưởng tượng ra các hình ảnh mục tiêu trung gian (subgoals), giúp robot tự động sửa lỗi (như gắp lại vật thể bị rơi) mà không cần dữ liệu phục hồi.
- **Thích ứng trừu tượng (Subtractive Adaptation):** Kỹ thuật Deletion Tuning trên RoboJEPA không sửa trọng số mà chỉ học mặt nạ nhị phân để loại bỏ các mạch can thiệp, giữ được 98.5% hiệu năng tinh chỉnh toàn bộ (FFT) trong khi chỉ cần bộ nhớ 29.1–41.2 MiB.

---

## Nguồn (5)
- [[2026-12-17_radar_Cosmos-Latent-Policy_Video_Fou|Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space]] · [link](https://arxiv.org/abs/2612.23913) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_KeyTree_Efficient_RL_Post-Trai|KeyTree: Efficient RL Post-Training for Interactive Robot World Models with Adaptive Prefix Trees]] · [link](https://arxiv.org/abs/2612.19717) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Robotic_Reward-R1_RL-Based_Rew|Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy]] · [link](https://arxiv.org/abs/2612.19314) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Planning_Far_by_Imagining_Near|Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models]] · [link](https://arxiv.org/abs/2612.20149) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_Deletion_Tuning_for_JEPA_World|Deletion Tuning for JEPA World Models: Subtractive Adaptation for Robot Control]] · [link](https://arxiv.org/abs/2612.20225) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
