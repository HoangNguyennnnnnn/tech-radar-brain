---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2027-01-01
status: draft
source_count: 7
---

# Mô hình Sinh, Mã hoá và Chỉnh sửa Hình ảnh/Video — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Sinh, Mã hoá và Chỉnh sửa Hình ảnh-Video]] · 7 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Công nghệ sinh nội dung thị giác tập trung vào tối ưu hóa tham số và khả năng kiểm soát chi tiết. Mô hình R-DiT đưa ra cơ chế đệ quy thời gian (recursion depth), giúp các mô hình Diffusion đạt chỉ số FID 1.65 trên ImageNet chỉ với 3 khối Transformer bằng cách lặp lại biểu diễn ẩn. Công cụ OmniTokenizer kết hợp cơ chế chú ý cửa sổ (window attention) và chú ý nguyên nhân (causal attention) để mã hóa thống nhất cả ảnh và video.

Trong mảng chỉnh sửa chính xác, PreciseGen kết hợp chiến lược Plan-and-Execute để điều hướng token thị giác theo khung tọa độ bounding-box và căn chỉnh vị trí RoPE theo biên đối tượng. Đối với video, LoRA "H3 Vanish Anything" cho phép xóa bỏ vật thể (khói, dây cáp, người) bằng một câu lệnh văn bản mà không cần vẽ mask thủ công. Khung làm việc DesignX hỗ trợ phân rã ảnh raster thành các lớp vector/văn bản chỉnh sửa được. Để sinh thế giới 3D nhất quán qua các góc nhìn, WorldBind gắn kết thuộc tính bề mặt (surfel) với khung hình đáng tin cậy để loại bỏ trôi tích tụ trong các vòng lặp dài.

---

## Nguồn (7)
- [[2027-01-01_radar_Reelvolve_Recursively_Self-Evo|Reelvolve: Recursively Self-Evolving Code-Video Agents]] · [link](https://arxiv.org/abs/2612.45391) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_R-DiT_Recursive_Diffusion_Tran|R-DiT: Recursive Diffusion Transformers]] · [link](https://arxiv.org/abs/2612.48479) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_DesignX_Coding_and_Generation_|DesignX: Coding and Generation for Recommendation-Based Visual Design]] · [link](https://arxiv.org/abs/2612.43775) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-01_radar_WorldBind_Surfel-Anchored_Memo|WorldBind: Surfel-Anchored Memory for Persistent World Generation]] · [link](https://arxiv.org/abs/2612.47186) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_PreciseGen_Enabling_Precise_Im|PreciseGen: Enabling Precise Image Generation and Editing in Unified Multimodal Models]] · [link](https://arxiv.org/abs/2612.47191) · 📅 2026-12-31T00:00:00.000Z
- [[2027-01-01_radar_subashH3-Vanish-Anything_model|subash/H3-Vanish-Anything — model video-to-video đang nổi trên Hugging Face]] · [link](https://huggingface.co/subash/H3-Vanish-Anything) · 📅 2026-12-27T09:54:38.000Z
- [[2027-01-01_radar_OmniTokenizer_A_Joint_Image-Vi|OmniTokenizer: A Joint Image-Video Tokenizer for Visual Generation]] · [link](https://arxiv.org/abs/2406.09399) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
