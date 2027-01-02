---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2027-01-02
status: draft
source_count: 9
---

# Mô hình và Thuật toán Sinh/Chỉnh sửa Video và Hình ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình và Thuật toán Sinh-Chỉnh sửa Video và Hình ảnh]] · 9 nguồn · 🗓 2027-01-02

## Tổng hợp đầy đủ

Các nghiên cứu tập trung giải quyết bài toán độ trễ, tính nhất quán và chi phí tính toán trong xử lý video/hình ảnh:

- **Sinh hình ảnh và Avatar thời gian thực (DreamLite2, DofiAvatar, DaCapo)**: DreamLite2 cung cấp phiên bản Mobile 4 bước không cần CFG phục vụ chỉnh sửa và ghép ảnh trên điện thoại. DofiAvatar sử dụng cơ chế Diffusion Forcing và Rolling Forcing chắt lọc để phát video trực tiếp giá rẻ. DaCapo áp dụng kỹ thuật neo thưa (sparse anchoring) và tổng hợp luồng để duy trì tính nhất quán của nhân vật, ánh sáng và nhép môi trong các video dài.
- **Tính nhất quán không gian - thời gian (PanoExchange, SketchInbetween, CineLong, WEAVE)**: PanoExchange kết hợp dự đoán trạng thái toàn cảnh (panoramic) với góc nhìn cá nhân để duy trì sự nhất quán giữa nhiều agent. SketchInbetween sử dụng chú ý thưa chuyển động để vẽ khung hình trung gian cho hoạt họa nét vẽ. CineLong giới thiệu bộ dữ liệu CineLong-709K (20.000 giờ) cùng bộ nhớ ngắn/dài hạn GDMA để duy trì kịch bản âm thanh-hình ảnh xuyên suốt nhiều cảnh quay.
- **Tối ưu hóa thuật toán (Dropout Forcing, DaF-Flow)**: Dropout Forcing giải quyết hiện tượng tích tụ lỗi lịch sử trong sinh video bằng cách thả ngẫu nhiên giá trị Value (V dropout) giữ nguyên Key. DaF-Flow hợp nhất quá trình chắt lọc 1 bước (one-step generation) và quên khái niệm (concept unlearning) thông qua dòng độ dốc Wasserstein.

---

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
