---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- Web-VLA
- SHARP
- KGOT-VLA
- Vision-Language-Action
- Internet Videos
- Token Compression
- Viewpoint Robustness
updated: '2026-12-23'
status: draft
source_count: 3
---

# Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet

> 📈 Xu hướng · 3 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- Web-VLA tự động lọc 85,000 giờ video thao tác từ 1.5 triệu giờ video thô trên Internet để tiền huấn luyện mô hình VLA chung.
- Phương pháp SHARP cải thiện tính ổn định của góc nhìn camera 3D bằng cách áp dụng biến đổi đồng dạng 2D (homography) cực nhẹ trong quá trình tinh chỉnh.
- KGOT-VLA nén 75%–87.5% lượng token hình ảnh đầu vào, giúp tăng tốc độ suy luận của mô hình VLA lên $1.20\times - 1.62\times$ trên GPU RTX 4090.
- Các kỹ thuật này giữ nguyên tỷ lệ gắp thành công của robot thực tế (như $\pi_{0.5}$ hay OpenVLA) trong khi giảm đáng kể chi phí dữ liệu và tính toán.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet (chi tiết)|Tiền huấn luyện Mô hình Vision-Language-Action Từ Video Internet — chi tiết]]

## Nguồn (3)
- [[2026-12-18_radar_Web-VLA_Pretraining_Generalist|Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos]] · [link](https://arxiv.org/abs/2612.25745) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Rethinking_High-Fidelity_View_|Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs]] · [link](https://arxiv.org/abs/2612.25825) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Kernel-Guided_Optimal_Transpor|Kernel-Guided Optimal Transport for Visual Token Compression in Vision-Language-Action Policies]] · [link](https://arxiv.org/abs/2612.26459) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Biểu diễn và giải mã tri thức đa phương tiện Vision-Language]]
- [[Radar — Tối ưu hóa và Độ tin cậy cho Robot dựa trên Vision-Language-Action (VLA)]]