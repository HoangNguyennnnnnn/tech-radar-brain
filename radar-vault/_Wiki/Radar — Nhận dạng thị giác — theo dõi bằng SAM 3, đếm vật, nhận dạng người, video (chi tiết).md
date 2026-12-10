---
source_count: 16
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video]] · 16 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một tin và 11 bài arXiv về nhận dạng và hiểu hình ảnh, video.

- DuSAM: backbone nhận dạng thị giác lấy bộ nhớ liên kết hai kho (làm việc + dài hạn) làm nguyên lý tổ chức. [[2026-11-27_radar_Memory_as_the_Backbone_A_Dual-|nguồn]]
- LGCount: diffusion dẫn bằng bố cục cho [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|đếm vật thể]] zero-shot — chỉ rõ [[Radar — Độ tin cậy của VLM — ảo giác thị giác, biết từ chối, cảm nhận số|đếm]] gì, ở vùng nào, bỏ qua vật gây nhiễu nào. [[2026-11-27_radar_LGCount_Layout-Guided_Diffusio|nguồn]]
- EgoCARBS: kết hợp video góc nhìn thứ nhất với cảm biến âm chủ động để hiểu hành động trong bếp khi tay rời khỏi khung hình. [[2026-11-27_radar_EgoCARBS_Egocentric_Video_Meet|nguồn]]
- CoSMo: không gian phổ gọn cho chuyển động cơ thể trong video — mỗi chuyển động là một mã để so sánh, chỉnh, chuyển sang người khác, nội suy mà không cần huấn luyện. [[2026-11-27_radar_CoSMo_A_Compact_Spectral_Space|nguồn]]
- Phát hiện người đi bộ bền vững khi phương thức bất định (RGB ban ngày + hồng ngoại nhiệt ban đêm cho giám sát 24 giờ). [[2026-11-21_radar_Robust_Pedestrian_Detection_wi|nguồn]]
- Nhận dạng chữ trong cảnh với từ vựng mở (cả từ ngoài từ điển) bằng [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] ảnh giả và margin loss. [[2026-11-21_radar_Open-Vocabulary_Scene_Text_Rec|nguồn]]
- MV-JEPA: post-train encoder video kiểu JEPA để hiểu xuyên góc nhìn nhờ tận dụng cặp camera. [[2026-11-21_radar_MV-JEPA_Post-Training_Video_En|nguồn]]
- Sinh chuỗi ánh nhìn vô hạn cho video bằng diffusion tự hồi quy, thay cho bản đồ saliency hay scanpath vốn làm mất chi tiết. [[2026-11-21_radar_Infinite_Gaze_Generation_for_V|nguồn]]
- Identity World Model: [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|nhận dạng người]] trong một thế giới tiềm ẩn 'tưởng tượng', gắn danh tính với đặc điểm bền thay vì quần áo, tư thế, góc nhìn. [[2026-11-21_radar_Identity_World_Model_Recognizi|nguồn]]
- Phân đoạn vật thể ngụy trang trong điều kiện ảnh suy giảm thực tế bằng tách nhân tố nội dung và suy giảm. [[2026-11-21_radar_Beyond_Restoration_Content-Deg|nguồn]]
- Mô hình nền thị giác có thật sự 'nền tảng' cho phân đoạn ảnh kính hiển vi điện tử dị loại không. [[2026-11-21_radar_Are_Vision_Foundation_Models_F|nguồn]]
- tamserve (Show HN): [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|theo dõi đối tượng]] thời gian thực trên camera trực tiếp bằng [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|SAM 3]] — gõ 'forklift' là tìm và bám; [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|SAM 3]] gốc chỉ ~8 fps và hết bộ nhớ với [[Radar — VLM cho video và suy luận không gian|video dài]]. [[2026-11-21_radar_Show_HN_Open-source_real-time_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về phân đoạn và nhận dạng ảnh.

- Đánh giá [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|SAM3]] với prompt văn bản để phân đoạn thân tàu, tấm pin, ăng-ten, động cơ đẩy khi kiểm tra [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|tàu vũ trụ]] trong giới hạn kích thước, khối lượng, điện năng trên tàu [[2026-12-03_radar_Frozen_Vision-Language_Models_|nguồn]]
- Words to Masks: định vị cấp pixel bằng cách đọc trực tiếp biểu diễn có sẵn của MLLM, không cần bộ phân đoạn chuyên dụng đắt tiền [[2026-12-03_radar_Words_to_Masks_Pixel_Grounding|nguồn]]
- Biểu diễn sự kiện lấy cấu trúc làm trung tâm cho phân đoạn thực thể trên [[Radar — Nhận dạng thị giác — theo dõi bằng SAM 3, đếm vật, nhận dạng người, video|camera sự kiện]] mà không cần nhãn mặt nạ [[2026-12-03_radar_Structure-Centric_Event_Repres|nguồn]]
- TePIC: giải thích bộ phân loại ảnh bằng nguyên mẫu có kèm mô tả văn bản, thay vì ảnh nguyên mẫu không lời [[2026-12-03_radar_TePIC_Text-Driven_Prototypes_f|nguồn]]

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