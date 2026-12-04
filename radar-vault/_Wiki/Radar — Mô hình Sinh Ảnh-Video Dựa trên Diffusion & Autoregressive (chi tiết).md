---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-04'
status: draft
source_count: 4
---

# Mô hình Sinh Ảnh/Video Dựa trên Diffusion & Autoregressive — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive]] · 4 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các kỹ thuật sinh hình ảnh và video mới đang rút ngắn khoảng cách về chất lượng và tốc độ. Khung IRD cải thiện Discrete Diffusion bằng cách tái sử dụng các dự đoán chưa cam kết từ bước trước để duy trì hướng dẫn ngữ nghĩa đầy đủ trong suốt quá trình khử nhiễu. Khung RL trực tuyến DiffusionPOND hoạt động dựa trên việc ghép nối phân phối các rollout thưởng cao/thấp mà không cần mô hình giáo viên hay gradient thưởng, nâng điểm VBench của Wan2.1 1.4B lên 84.25 và tăng chất lượng video 20.1% ở cấu hình 14B. Trong mảng sinh ảnh tự hồi quy, CHARM áp dụng Hilbert order – đạt số mũ HOlder tối ưu $\beta=1/2$ – kết hợp nén vùng theo lũy thừa 4 để giảm chi phí KV cache xuống $\mathcal{O}(\log n)$, tăng tốc độ xử lý gấp 19,75 lần ở độ phân giải 256 và 512. Cuối cùng, nghiên cứu tinh chỉnh U-Net nhỏ trên Stable Diffusion 2 chứng minh khả năng thay đổi chi tiết cảnh quan nhà ở dựa trên mask mà giữ nguyên các vùng xung quanh với chỉ số SSIM 0,998.

---

## Nguồn (4)
- [[2026-12-04_radar_Harnessing_Intact_Semantic_Rep|Harnessing Intact Semantic Representation for Discrete Visual Generation]] · [link](https://arxiv.org/abs/2612.03282) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Domain-Adapted_Stable_Diffusio|Domain-Adapted Stable Diffusion for Mask-Guided Residential Landscape Inpainting: A Small-Data Case Study]] · [link](https://arxiv.org/abs/2612.03083) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_DiffusionPOND_Scalable_and_Onl|DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models]] · [link](https://arxiv.org/abs/2612.03900) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_CHARM_Compressible_Hilbert_Ord|CHARM: Compressible Hilbert Order Autoregressive Model for Image Generation]] · [link](https://arxiv.org/abs/2612.03308) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nhận diện Ảnh Sinh bởi AI]]