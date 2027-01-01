---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- khôi phục ảnh
- siêu phân giải
- phơi sáng
- video diffusion
- camera SPAD
- tô màu video
- VAE
updated: '2027-01-01'
status: draft
source_count: 9
---

# Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng

> 🔬 Nghiên cứu · 9 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Không bịa chi tiết: siêu phân giải chỉ chuyển phần chi tiết tin cậy từ ảnh tham chiếu, tránh chi tiết thuyết phục nhưng sai [[2026-11-27_radar_Recovering_What_Matters_Transf|nguồn]].
- Khôi phục: all-in-one ở tầng độ phân giải cao [[2026-11-27_radar_What_Is_Redundant_at_High_Reso|nguồn]]; phơi sáng sai không đồng đều trong cùng ảnh [[2026-11-21_radar_Rethinking_Exposure_Correction|nguồn]]; video zero-shot không nhấp nháy nhờ mô hình khuếch tán video [[2026-11-21_radar_Zero-Shot_Video_Restoration_an|nguồn]].
- Dữ liệu và benchmark: mô phỏng 3D sinh dữ liệu cho camera photon đơn SPAD [[2026-11-27_radar_A_3D_Simulator_for_Passive_SPA|nguồn]]; tách dịch chuyển môi trường/cảm biến trong benchmark thị giác vật lý [[2026-11-27_radar_Separating_Environment_and_Sen|nguồn]].
- Benchmark đầu tiên cho tô màu video, so sánh 13 phương pháp [[2026-12-03_radar_A_Comprehensive_Benchmark_for_|nguồn]]; VAE điều hướng theo tần số khôi phục chi tiết mất trong latent [[2026-12-03_radar_Frequency-Steered_VAEs_Restori|nguồn]]; lịch lấy mẫu riêng theo vùng khi khôi phục ảnh [[2026-12-03_radar_Trajectory_Drift_Guides_Dynami|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng (chi tiết)|Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng — chi tiết]]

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

## Liên quan
- [[Radar — Mô hình Sinh, Mã hoá và Chỉnh sửa Hình ảnh-Video]]
- [[Radar — Mô hình Sinh Ảnh-Video Dựa trên Diffusion & Autoregressive]]