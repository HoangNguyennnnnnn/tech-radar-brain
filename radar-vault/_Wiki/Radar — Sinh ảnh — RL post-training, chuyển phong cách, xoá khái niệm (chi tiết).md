---
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm]] · 17 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

11 bài arXiv về mô hình sinh ảnh.

- TIDIER: căn chỉnh mô hình text-to-image bằng phát hiện, diễn giải và sửa nội dung thù ghét có tri thức dẫn đường — thay cho lọc đầu cuối vốn kiểm duyệt quá mức. [[2026-12-01_radar_TIDIER_Text-to-Image_Alignment|nguồn]]
- RL [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]] thực sự dạy gì cho mô hình [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm|text-to-image]]? [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm|Flow-GRPO]] nâng GenEval của SD3.5-M từ 0,63 lên 0,95 — bài đo bao nhiêu phần đã có sẵn trong mẫu của mô hình gốc. [[2026-11-27_radar_What_Does_RL_Post-Training_Tea|nguồn]]
- Lý giải mode collapse trong mô hình khuếch tán và flow dưới classifier-free guidance. [[2026-11-27_radar_Understanding_Mode_Collapse_in|nguồn]]
- StyleID++: truy xuất phong cách tách khỏi vị trí, giữ nhất quán cấu trúc trên nhiều kiến trúc diffusion — chuyển phong cách bằng attention injection có lỗi do tín hiệu vị trí. [[2026-11-27_radar_StyleID_Position-Decoupled_and|nguồn]]
- Chọn token ảnh bằng suy luận MAP với cùng [[Radar — Công cụ lập trình & Tối ưu hóa hiệu năng|tokenizer]] — gán mã gần nhất độc lập cho từng [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] không tối ưu cho bộ giải mã. [[2026-11-27_radar_Same_Tokenizer_Better_Tokens_C|nguồn]]
- MotifFlow: chuyển phong cách không cần huấn luyện từ màu sắc đến hoạ tiết trong rectified flow transformer (FLUX). [[2026-11-27_radar_MotifFlow_Training-Free_Self-C|nguồn]]
- RL đáng giá bao nhiêu mẫu? So best-of-N với RL [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]] cho mô hình [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm|text-to-image]] trên phần thưởng kiểm tra tự động được. [[2026-11-27_radar_How_Many_Samples_Is_RL_Worth_B|nguồn]]
- Z-Erase: xoá khái niệm cho diffusion transformer một luồng (single-stream) — cơ chế an toàn gỡ khái niệm không mong muốn khỏi mô hình text-to-image. [[2026-11-21_radar_Z-Erase_Enabling_Concept_Erasu|nguồn]]
- StyleQoRA: LoRA nhận biết chất lượng cho chỉnh sửa ảnh đa phong cách với ít mẫu. [[2026-11-21_radar_StyleQoRA_Quality-Aware_Low-Ra|nguồn]]
- 'Show, Don't Tell': biến [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|suy luận tiềm ẩn]] thành chính quá trình sinh ảnh, cho mô hình [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm|text-to-image]] suy luận và tinh chỉnh ngay trong lúc sinh. [[2026-11-21_radar_Show_Dont_Tell_Morphing_Latent|nguồn]]
- CalibCache: hiệu chỉnh động lực [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] giữa bước cache và bước tính đầy đủ cho diffusion transformer, giữ chất lượng khi tăng tốc sinh ảnh. [[2026-11-21_radar_CalibCache_Cache-to-Full_Featu|nguồn]]

**🔄 Bổ sung 2026-12-04:**
6 bài arXiv (3/12) về tăng tốc, gỡ học và chỉnh sửa trong mô hình sinh ảnh.

- Hiểu và gỡ học các đặc trưng thị giác chi tiết (biểu cảm, màu, kết cấu, trạng thái vật) trong mô hình khuếch tán, thay vì xoá cả khái niệm [[2026-12-03_radar_What_Where_and_How_Understandi|nguồn]]
- [[Radar — Sinh ảnh — RL post-training, chuyển phong cách, xoá khái niệm|fwDiT]]: chuyển tiếp [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] nội bộ giữa các bước lấy mẫu của diffusion transformer, thay vì chỉ truyền qua latent ít chiều [[2026-12-03_radar_fwDiT_Boosting_Diffusion_Trans|nguồn]]
- Bộ đệm bỏ bước cho mô hình khuếch tán: bỏ bước trước rồi bù sai sau để mẫu không trôi khỏi bản không dùng đệm [[2026-12-03_radar_Skip_Now_Correct_Later_Hindsig|nguồn]]
- Linked flow: sau một bước tiền huấn luyện, flow matching sinh mẫu một bước nhanh và chính xác, tránh giải phương trình vi phân tốn kém [[2026-12-03_radar_Linked_flows_-_accelerating_fl|nguồn]]
- Huấn luyện mô hình khuếch tán trên đa tạp cong theo kiểu khử nhiễu (DSM) nhờ thêm động lượng và tách bước, thay cho cách khớp điểm ngầm tốn kém [[2026-12-03_radar_Enabling_Denoising_Score_Match|nguồn]]
- HoliLight: một khung chung cho hiểu nguồn sáng, ước lượng bản đồ môi trường và chiếu sáng lại ảnh, vốn được làm riêng rẽ [[2026-12-03_radar_HoliLight_Holistic_Lighting_Un|nguồn]]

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