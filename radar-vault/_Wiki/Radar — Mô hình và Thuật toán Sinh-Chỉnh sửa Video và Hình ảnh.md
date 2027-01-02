---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["DreamLite2", "CineLong", "DaCapo", "DofiAvatar", "PanoExchange", "SketchInbetween", "Dropout Forcing", "WEAVE"]
updated: 2027-01-02
status: draft
source_count: 9
---

# Mô hình và Thuật toán Sinh/Chỉnh sửa Video và Hình ảnh

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🆕 Mới 2027-01-02

## Điểm chính

- ByteDance ra mắt DreamLite2 (0.39B), mô hình Diffusion Transformer nhỏ gọn hỗ trợ tạo và sửa ảnh trên thiết bị di động.
- DofiAvatar-5B đạt tốc độ sinh video 24 FPS trên chip Ascend 910B4 với chi phí ước tính khoảng 0,005 USD/phút video.
- DaCapo cho phép thay thế nhân vật trong video kéo dài nhiều phút ở thời gian thực mà không cần dùng mask hay khung xương.
- Kỹ thuật Dropout Forcing tăng cường độ ổn định và giảm 11,1% độ trễ suy luận cho các mô hình sinh video autoregressive từ 1 đến 4 phút.
- Framework WEAVE tái tạo ảnh dựa trên góc nhìn tham chiếu thông qua chiếu lại hình học 3D mà không cần fine-tune theo từng cảnh.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mô hình và Thuật toán Sinh-Chỉnh sửa Video và Hình ảnh (chi tiết)|Mô hình và Thuật toán Sinh/Chỉnh sửa Video và Hình ảnh — chi tiết]]

## Nguồn (9)
- [[2027-01-02_radar_DofiAvatar_Towards_Cost-Effici|DofiAvatar: Towards Cost-Efficient and Deployable Real-Time Avatar Generation]] · [link](https://arxiv.org/abs/2612.47762) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_PanoExchange_Consistent_Multi-|PanoExchange: Consistent Multi-Agent World Modeling with a Shared Panoramic State]] · [link](https://arxiv.org/abs/2612.47118) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_Learning_Motion_Correspondence|Learning Motion Correspondence for Generative Line-Art Inbetweening]] · [link](https://arxiv.org/abs/2612.47616) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_Dropout_Forcing_Unbiased_Histo|Dropout Forcing: Unbiased Historical Regularization for Minute-Scale Video Generation]] · [link](https://arxiv.org/abs/2612.49296) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_CineLong_Consistent_Long-Horiz|CineLong: Consistent Long-Horizon Multi-Shot Audio-Visual Generation]] · [link](https://arxiv.org/abs/2612.48799) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_WEAVE_Warp_Every_Angle_via_3D_|WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion]] · [link](https://arxiv.org/abs/2612.31360) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-02_radar_DaCapo_Unified_Real-Time_Chara|DaCapo: Unified Real-Time Character Replacement for Minute-Scale Videos]] · [link](https://arxiv.org/abs/2612.41409) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-02_radar_Fiber-wise_Wasserstein_Gradien|Fiber-wise Wasserstein Gradient Flow Distillation for One-step Generation with Concept Unlearning]] · [link](https://arxiv.org/abs/2612.49851) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_ByteDanceDreamLite2_model_text|ByteDance/DreamLite2 — model text-to-image đang nổi trên Hugging Face]] · [link](https://huggingface.co/ByteDance/DreamLite2) · 📅 2026-12-30T12:01:33.000Z
