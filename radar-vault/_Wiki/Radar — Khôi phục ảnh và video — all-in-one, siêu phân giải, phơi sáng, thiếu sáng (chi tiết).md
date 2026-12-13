---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

6 bài arXiv về khôi phục và tăng cường chất lượng ảnh, video.

- Thiết kế attention và feed-forward hiệu quả cho [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|khôi phục ảnh]] all-in-one ở các tầng độ phân giải cao vốn tốn tính toán. [[2026-11-27_radar_What_Is_Redundant_at_High_Reso|nguồn]]
- Tách dịch chuyển môi trường/cảm biến khỏi giao thức thu thập trong benchmark thị giác vật lý (chọn tham số camera theo môi trường). [[2026-11-27_radar_Separating_Environment_and_Sen|nguồn]]
- [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|Siêu phân giải]] dựa trên ảnh tham chiếu chính xác hơn: chỉ chuyển phần chi tiết tin cậy, tránh chi tiết trông thuyết phục nhưng sai nội dung. [[2026-11-27_radar_Recovering_What_Matters_Transf|nguồn]]
- Trình mô phỏng 3D sinh dữ liệu có nhãn cho [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|camera SPAD]] thụ động (photon đơn, [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|phơi sáng]] ngắn cho thiếu sáng) vốn khan hiếm dữ liệu. [[2026-11-27_radar_A_3D_Simulator_for_Passive_SPA|nguồn]]
- Khôi phục và tăng cường video zero-shot với sự hỗ trợ của mô hình khuếch tán video, tránh nhấp nháy theo thời gian khi áp phương pháp ảnh lên video. [[2026-11-21_radar_Zero-Shot_Video_Restoration_an|nguồn]]
- Xét lại hiệu chỉnh [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|phơi sáng]] cho suy giảm không đồng đều theo không gian — nhiều lỗi [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|phơi sáng]] cùng tồn tại trong một ảnh thực. [[2026-11-21_radar_Rethinking_Exposure_Correction|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về khôi phục và tô màu ảnh, video.

- Benchmark đầu tiên cho [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|tô màu video]] và lan truyền màu, so sánh 13 phương pháp trong nhiều điều kiện [[2026-12-03_radar_A_Comprehensive_Benchmark_for_|nguồn]]
- [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|VAE]] trong mô hình khuếch tán ẩn làm mất chi tiết tần số cao ở latent độ phân giải thấp; đề xuất [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|VAE]] điều hướng theo tần số để khôi phục chi tiết [[2026-12-03_radar_Frequency-Steered_VAEs_Restori|nguồn]]
- [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|Khôi phục ảnh]] với suy luận động: dùng độ trôi quỹ đạo để chỉnh lịch lấy mẫu riêng cho từng vùng ảnh có mức hỏng khác nhau [[2026-12-03_radar_Trajectory_Drift_Guides_Dynami|nguồn]]

## Nguồn (9)
- [[2026-12-03_radar_A_Comprehensive_Benchmark_for_|A Comprehensive Benchmark for Evaluating Video Colorization and Color Propagation Methods]] · [link](https://arxiv.org/abs/2612.02608) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Frequency-Steered_VAEs_Restori|Frequency-Steered VAEs: Restoring Fine Details in Low-Resolution Latents]] · [link](https://arxiv.org/abs/2612.02680) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Trajectory_Drift_Guides_Dynami|Trajectory Drift Guides Dynamic Inference for Image Restoration]] · [link](https://arxiv.org/abs/2612.02943) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_What_Is_Redundant_at_High_Reso|What Is Redundant at High Resolution? Efficient Attention and Feed-Forward Design for All-in-One Image Restoration]] · [link](https://arxiv.org/abs/2611.33636) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Separating_Environment_and_Sen|Separating Environment and Sensor Shift from Acquisition Protocol in Physical Vision Benchmarks]] · [link](https://arxiv.org/abs/2611.33507) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Recovering_What_Matters_Transf|Recovering What Matters, Transferring Only What Is Reliable: Toward Precise Reference-Based Super-Resolution]] · [link](https://arxiv.org/abs/2611.33455) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_3D_Simulator_for_Passive_SPA|A 3D Simulator for Passive SPAD Imaging]] · [link](https://arxiv.org/abs/2611.33498) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Zero-Shot_Video_Restoration_an|Zero-Shot Video Restoration and Enhancement with Assistance of Video Diffusion Models]] · [link](https://arxiv.org/abs/2601.21922) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Rethinking_Exposure_Correction|Rethinking Exposure Correction for Spatially Non-uniform Degradation]] · [link](https://arxiv.org/abs/2604.04136) · 📅 Fri, 20 Nov 2026 00:00:00 -0500