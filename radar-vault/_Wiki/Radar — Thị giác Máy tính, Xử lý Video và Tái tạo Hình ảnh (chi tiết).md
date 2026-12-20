---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-20'
status: draft
source_count: 11
---

# Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thị giác Máy tính, Xử lý Video và Tái tạo Hình ảnh]] · 11 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Trong mảng học máy cho thị giác, thuật toán Route-then-Refine (RtR) giải quyết bài toán Few-Shot Continual Learning ở VLM bằng cách tách định tuyến (dựa trên không gian đóng nén) và nhận diện chi tiết (dựa trên không gian thích ứng tác vụ), đạt kết quả SOTA trên X-TAIL và MTIL. Đối với bài toán phát hiện bất thường công nghiệp, PRESS-AD sử dụng điểm dư PCA làm tiêu chuẩn chung cho việc thích ứng đặc trưng và phát hiện lỗi, đạt AUROC 99.18% trên MVTec-AD.

Về xử lý hình ảnh và video tiên tiến, Policy Forcing đưa ra cơ chế ẩn KV Cache theo thời gian cho các mô hình video diffusion, giải quyết hiện tượng trôi lệch chi tiết ở video dài. Đối với tái tạo 3D, LoopT^3 ứng dụng mạng TTT lặp lại như một bộ tối ưu hóa thần kinh, xử lý từ 16 đến 64 ảnh đầu vào với tốc độ nhanh hơn 30 lần so với tối ưu hóa truyền thống và nâng PSNR lên 1.25 dB. Khai thác sóng gián tiếp (NLOS), mô hình Neural Inverse Rendering mới tái tạo thành công thuộc tính phản xạ của cảnh bị che khuất thay vì chỉ dựng lại hình học đẳng hướng.

Mảng công cụ đa phương thức ghi nhận Nuqta OCR xuất bản 2 mô hình mở (0.89B và 4.75B) đọc tài liệu tiếng Ả Rập với chỉ số CER giảm xuống 0.111 trên KITAB-Bench, giữ nguyên dấu phụ gốc và chạy offline trực tiếp trên điện thoại. Kiến trúc Optio loại bỏ giới hạn số lượng lựa chọn đầu ra trong các mô hình quyết định âm thanh (như Qwen-Audio-Jev), duy trì 86-90% độ chính xác khi số lựa chọn mở rộng lên 50. Tập mã nguồn OpenAnimals thiết lập mô hình ARBase++ làm chuẩn chung cho bài toán tái định danh động vật (Animal Re-ID). 

Trong sinh video nói (talking avatar), KFCAvatar cung cấp khung điều khiển theo khung hình chính (keyframe) theo mốc thời gian bằng cách kết hợp chuyển động pseudo-video và thuật toán Keyframe-Anchored Directional Sampling, giữ nguyên tính đồng bộ môi và chất lượng hình ảnh mà không cần retraining. Bộ dữ liệu LongSTVG đóng góp 8,695 video dài (trung bình 7.2 phút) cho bài toán định vị không-thời gian kèm mô hình baseline RET-STVG. Cuối cùng, PercepT đưa ra thước đo độ không chắc chắn nhận thức nhằm đánh giá chất lượng ảnh cho bộ phân loại hình ảnh trước sự thay đổi góc chụp vật lý.

---

## Nguồn (11)
- [[2026-12-04_radar_Route-then-Refine_Decoupling_R|Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models]] · [link](https://arxiv.org/abs/2612.03260) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Policy_Forcing_Learning_KV_Cac|Policy Forcing: Learning KV Cache Masking Policy for AR Video Generation]] · [link](https://arxiv.org/abs/2612.03240) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Physically_Based_Neural_Invers|Physically Based Neural Inverse Rendering for Reflectance-Aware Non-Line-of-Sight Reconstruction]] · [link](https://arxiv.org/abs/2612.03146) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PercepT_Perceptual_Uncertainty|PercepT: Perceptual Uncertainty for Model-Specific Image Quality Estimation under Physical Capture Shifts]] · [link](https://arxiv.org/abs/2612.03111) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PRESS-AD_PCA_Residuals_for_Enc|PRESS-AD: PCA Residuals for Encoder Supervision and Scoring in Few-Shot Industrial Anomaly Detection]] · [link](https://arxiv.org/abs/2612.03160) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Optio-Audio-Jev_An_Open_Truly_|Optio-Audio-Jev: An Open, Truly Unified Interface for Audio Decisions]] · [link](https://arxiv.org/abs/2612.04027) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_OpenAnimals_On_the_Transferabi|OpenAnimals: On the Transferability of Visual Re-Identification from Humans to Animals]] · [link](https://arxiv.org/abs/2612.03107) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Nuqta_OCR_Open_Vision-Language|Nuqta OCR: Open Vision-Language Models for Arabic Document OCR with Faithful Diacritics (Tashkeel)]] · [link](https://arxiv.org/abs/2612.03484) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LoopT3_Looped_Test-Time_Traini|LoopT$^3$: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction]] · [link](https://arxiv.org/abs/2612.03196) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LongSTVG_A_Large-Scale_Benchma|LongSTVG: A Large-Scale Benchmark for Long-Form Spatio-Temporal Video Grounding]] · [link](https://arxiv.org/abs/2612.03197) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_KFCAvatar_Training-Free_Keyfra|KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation]] · [link](https://arxiv.org/abs/2612.03219) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật nén và xử lý thị giác-video trong học máy]]