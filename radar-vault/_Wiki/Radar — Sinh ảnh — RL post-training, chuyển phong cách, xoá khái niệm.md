---
type: note
aliases:
- text-to-image
- Flow-GRPO
- FLUX
- chuyển phong cách
- xoá khái niệm
- fwDiT
- diffusion caching
- linked flow
- gỡ học đặc trưng
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-09'
---

# Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm

> 🔬 Nghiên cứu · 17 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- RL cho text-to-image dạy được gì: Flow-GRPO nâng GenEval của SD3.5-M từ 0,63 lên 0,95, bài đo phần nào đã có sẵn trong mẫu của mô hình gốc [[2026-11-27_radar_What_Does_RL_Post-Training_Tea|nguồn]]; so best-of-N với RL theo số mẫu [[2026-11-27_radar_How_Many_Samples_Is_RL_Worth_B|nguồn]].
- Chuyển phong cách không cần huấn luyện: StyleID++ [[2026-11-27_radar_StyleID_Position-Decoupled_and|nguồn]], MotifFlow cho FLUX [[2026-11-27_radar_MotifFlow_Training-Free_Self-C|nguồn]]; LoRA chỉnh sửa đa phong cách ít mẫu [[2026-11-21_radar_StyleQoRA_Quality-Aware_Low-Ra|nguồn]].
- An toàn: xoá khái niệm cho diffusion transformer một luồng (Z-Erase) [[2026-11-21_radar_Z-Erase_Enabling_Concept_Erasu|nguồn]]; phát hiện và sửa nội dung thù ghét thay vì lọc đầu cuối (TIDIER) [[2026-12-01_radar_TIDIER_Text-to-Image_Alignment|nguồn]].
- Cơ chế và tốc độ: mode collapse dưới classifier-free guidance [[2026-11-27_radar_Understanding_Mode_Collapse_in|nguồn]]; [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận tiềm ẩn]] ngay trong lúc sinh [[2026-11-21_radar_Show_Dont_Tell_Morphing_Latent|nguồn]]; chọn token ảnh bằng MAP [[2026-11-27_radar_Same_Tokenizer_Better_Tokens_C|nguồn]]; hiệu chỉnh cache tăng tốc [[2026-11-21_radar_CalibCache_Cache-to-Full_Featu|nguồn]].
- Tăng tốc sinh: chuyển tiếp [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] giữa các bước của diffusion [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]] (fwDiT) [[2026-12-03_radar_fwDiT_Boosting_Diffusion_Trans|nguồn]]; bỏ bước rồi bù sai cho bộ đệm khuếch tán [[2026-12-03_radar_Skip_Now_Correct_Later_Hindsig|nguồn]]; flow matching sinh một bước (linked flow) [[2026-12-03_radar_Linked_flows_-_accelerating_fl|nguồn]].
- Gỡ học đặc trưng thị giác chi tiết như biểu cảm, màu, kết cấu [[2026-12-03_radar_What_Where_and_How_Understandi|nguồn]]; huấn luyện khuếch tán trên đa tạp cong [[2026-12-03_radar_Enabling_Denoising_Score_Match|nguồn]]; một khung chung cho hiểu nguồn sáng và chiếu sáng lại ảnh (HoliLight) [[2026-12-03_radar_HoliLight_Holistic_Lighting_Un|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm (chi tiết)|Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm — chi tiết]]

## Nguồn (17)
- [[2026-12-03_radar_What_Where_and_How_Understandi|What, Where, and How: Understanding and Unlearning Visual Features in Diffusion Models]] · [link](https://arxiv.org/abs/2612.02745) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_fwDiT_Boosting_Diffusion_Trans|fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding]] · [link](https://arxiv.org/abs/2612.02632) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Skip_Now_Correct_Later_Hindsig|Skip Now, Correct Later: Hindsight Integration for Step-Skipping Diffusion Caching]] · [link](https://arxiv.org/abs/2612.02624) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Linked_flows_-_accelerating_fl|Linked flows - accelerating flow matching using instantaneous transformations]] · [link](https://arxiv.org/abs/2612.02460) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Enabling_Denoising_Score_Match|Enabling Denoising Score Matching Type Training for Manifold Diffusion Model via Momentum and Splitting]] · [link](https://arxiv.org/abs/2612.02640) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_HoliLight_Holistic_Lighting_Un|HoliLight: Holistic Lighting Understanding, Estimation, and Editing]] · [link](https://arxiv.org/abs/2612.02776) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_TIDIER_Text-to-Image_Alignment|TIDIER: Text-to-Image Alignment via Knowledge- Guided Hate Detection, InterprEtation, and Repair]] · [link](https://arxiv.org/abs/2611.35485) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_What_Does_RL_Post-Training_Tea|What Does RL Post-Training Teach Text-to-Image Models? A Skill-Wise Analysis of Flow-GRPO]] · [link](https://arxiv.org/abs/2611.33316) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Understanding_Mode_Collapse_in|Understanding Mode Collapse in Diffusion Models under Classifier-Free Guidance]] · [link](https://arxiv.org/abs/2611.33719) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_StyleID_Position-Decoupled_and|StyleID++: Position-Decoupled and Structure-Coherent Style Retrieval across Diffusion Architectures]] · [link](https://arxiv.org/abs/2611.33323) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Same_Tokenizer_Better_Tokens_C|Same Tokenizer, Better Tokens: Choosing Image Tokens by MAP Inference]] · [link](https://arxiv.org/abs/2611.33261) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_MotifFlow_Training-Free_Self-C|MotifFlow: Training-Free, Self-Contained Style Transfer from Color to Motif in Rectified Flow Transformers]] · [link](https://arxiv.org/abs/2611.33371) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Many_Samples_Is_RL_Worth_B|How Many Samples Is RL Worth? Best-of-N versus RL Post-Training for Text-to-Image Models]] · [link](https://arxiv.org/abs/2611.33232) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Z-Erase_Enabling_Concept_Erasu|Z-Erase: Enabling Concept Erasure in Single-Stream Diffusion Transformers]] · [link](https://arxiv.org/abs/2603.25074) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_StyleQoRA_Quality-Aware_Low-Ra|StyleQoRA: Quality-Aware Low-Rank Adaptation for Few-Shot Multi-Style Editing]] · [link](https://arxiv.org/abs/2511.11236) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Show_Dont_Tell_Morphing_Latent|Show, Don't Tell: Morphing Latent Reasoning into Image Generation]] · [link](https://arxiv.org/abs/2602.02227) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_CalibCache_Cache-to-Full_Featu|CalibCache: Cache-to-Full Feature Dynamics Calibration for Diffusion Transformers]] · [link](https://arxiv.org/abs/2611.25296) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Điều chỉnh Độ đa dạng Ảnh trong Tinh chỉnh Mô hình Sinh]]