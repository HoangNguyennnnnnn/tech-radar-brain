---
aliases:
- SAM 3
- theo dõi đối tượng
- đếm vật thể
- nhận dạng người
- video góc nhìn thứ nhất
- SAM3
- tàu vũ trụ
- camera sự kiện
- định vị pixel
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video

> 🔬 Nghiên cứu · 16 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Công cụ: tamserve theo dõi đối tượng thời gian thực bằng SAM 3 trên camera trực tiếp — SAM 3 gốc chỉ ~8 fps và hết bộ nhớ với video dài [[2026-11-21_radar_Show_HN_Open-source_real-time_|nguồn]].
- Bền trong điều kiện thực: phát hiện người đi bộ RGB + hồng ngoại nhiệt 24 giờ [[2026-11-21_radar_Robust_Pedestrian_Detection_wi|nguồn]]; phân đoạn vật ngụy trang trong ảnh suy giảm [[2026-11-21_radar_Beyond_Restoration_Content-Deg|nguồn]]; mô hình nền có thật sự 'nền tảng' cho ảnh kính hiển vi điện tử [[2026-11-21_radar_Are_Vision_Foundation_Models_F|nguồn]]; nhận dạng người theo đặc điểm bền thay vì quần áo (Identity World Model) [[2026-11-21_radar_Identity_World_Model_Recognizi|nguồn]].
- Video và chuyển động: hiểu hành động trong bếp bằng video góc nhìn thứ nhất và cảm biến âm (EgoCARBS) [[2026-11-27_radar_EgoCARBS_Egocentric_Video_Meet|nguồn]]; mã hoá chuyển động cơ thể thành không gian phổ (CoSMo) [[2026-11-27_radar_CoSMo_A_Compact_Spectral_Space|nguồn]]; encoder video hiểu xuyên góc nhìn (MV-JEPA) [[2026-11-21_radar_MV-JEPA_Post-Training_Video_En|nguồn]]; sinh chuỗi ánh nhìn [[2026-11-21_radar_Infinite_Gaze_Generation_for_V|nguồn]].
- [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số|Đếm]] vật zero-shot dẫn bằng bố cục (LGCount) [[2026-11-27_radar_LGCount_Layout-Guided_Diffusio|nguồn]]; nhận dạng chữ trong cảnh từ vựng mở [[2026-11-21_radar_Open-Vocabulary_Scene_Text_Rec|nguồn]]; backbone bộ nhớ liên kết hai kho (DuSAM) [[2026-11-27_radar_Memory_as_the_Backbone_A_Dual-|nguồn]].
- SAM3 với prompt văn bản để phân đoạn bộ phận tàu vũ trụ khi kiểm tra trên quỹ đạo với giới hạn điện năng [[2026-12-03_radar_Frozen_Vision-Language_Models_|nguồn]].
- Định vị pixel bằng đọc biểu diễn MLLM (Words to Masks) [[2026-12-03_radar_Words_to_Masks_Pixel_Grounding|nguồn]]; phân đoạn trên camera sự kiện không cần nhãn mặt nạ [[2026-12-03_radar_Structure-Centric_Event_Repres|nguồn]]; nguyên mẫu có mô tả văn bản để giải thích phân loại ảnh (TePIC) [[2026-12-03_radar_TePIC_Text-Driven_Prototypes_f|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video (chi tiết)|Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video — chi tiết]]

## Nguồn (16)
- [[2026-12-03_radar_Frozen_Vision-Language_Models_|Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection]] · [link](https://arxiv.org/abs/2612.02787) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Words_to_Masks_Pixel_Grounding|Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations]] · [link](https://arxiv.org/abs/2612.02971) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Structure-Centric_Event_Repres|Structure-Centric Event Representation for Event-Mask-Annotation-Free Instance Segmentation]] · [link](https://arxiv.org/abs/2612.03261) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_TePIC_Text-Driven_Prototypes_f|TePIC: Text-Driven Prototypes for Image Classification]] · [link](https://arxiv.org/abs/2612.02791) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Memory_as_the_Backbone_A_Dual-|Memory as the Backbone: A Dual-Store Associative Memory Architecture for Visual Recognition]] · [link](https://arxiv.org/abs/2611.33475) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_LGCount_Layout-Guided_Diffusio|LGCount: Layout-Guided Diffusion for Zero-Shot Object Counting]] · [link](https://arxiv.org/abs/2611.33344) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_EgoCARBS_Egocentric_Video_Meet|EgoCARBS: Egocentric Video Meets Active Acoustics for Kitchen Action Understanding]] · [link](https://arxiv.org/abs/2611.33565) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_CoSMo_A_Compact_Spectral_Space|CoSMo: A Compact Spectral Space of Body Motion in Video]] · [link](https://arxiv.org/abs/2611.33296) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Robust_Pedestrian_Detection_wi|Robust Pedestrian Detection with Uncertain Modality]] · [link](https://arxiv.org/abs/2602.06363) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Open-Vocabulary_Scene_Text_Rec|Open-Vocabulary Scene Text Recognition via Pseudo-Image Labeling and Margin Loss]] · [link](https://arxiv.org/abs/2403.07518) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MV-JEPA_Post-Training_Video_En|MV-JEPA: Post-Training Video Encoders for Cross-View Understanding]] · [link](https://arxiv.org/abs/2611.25172) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Infinite_Gaze_Generation_for_V|Infinite Gaze Generation for Videos with Autoregressive Diffusion]] · [link](https://arxiv.org/abs/2603.24938) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Identity_World_Model_Recognizi|Identity World Model: Recognizing People in an Imagined Latent World]] · [link](https://arxiv.org/abs/2611.25204) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Beyond_Restoration_Content-Deg|Beyond Restoration: Content-Degradation Factor Unfolding for Real-World Concealed Object Segmentation]] · [link](https://arxiv.org/abs/2611.25239) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Are_Vision_Foundation_Models_F|Are Vision Foundation Models Foundational for Electron Microscopy Image Segmentation?]] · [link](https://arxiv.org/abs/2602.08505) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Show_HN_Open-source_real-time_|Show HN: Open-source, real-time object tracking for live video feeds]] · [link](https://github.com/aryamandarda/tamserve) · 📅 Mon, 16 Nov 2026 21:14:39 +0000