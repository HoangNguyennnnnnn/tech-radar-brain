---
aliases:
- computer use
- GUI agent
- MolmoWeb 2
- Nemotron
- PhoneWorld
- CUAnything
- SparseGUI
- UI-TARS
- OSWorld
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Agent điều khiển máy tính, web và điện thoại

> 🔬 Nghiên cứu · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Mô hình mới: Ai2 MolmoWeb 2 — agent web thị giác mở huấn luyện bằng RL, công bố cả dữ liệu và mã [[2026-12-02_radar_Introducing_MolmoWeb_2_Advanci|nguồn]]; [[NVIDIA]] hướng dẫn post-train [[Radar — Khung tối ưu chi phí trợ lý bán lẻ NVIDIA Nemotron|Nemotron 3.5 Super VL]] thành [[Radar — Agent Điều khiển Máy tính Thời gian Thực|computer-use agent]] chuyên biệt [[2026-12-01_radar_Post-Train_NVIDIA_Nemotron_35_|nguồn]].
- Giao diện đổi trong lúc agent suy nghĩ: mô hình 4 'đồng hồ' giải thích vì sao chọn đúng hành động vẫn thất bại [[2026-11-27_radar_One_Step_Four_Clocks_How_GUI_A|nguồn]].
- Nhanh và rẻ hơn: mô hình nhỏ nháp từng bước, biết khi nào tin bản nháp (Vanguard) [[2026-11-21_radar_Vanguard_Knowing_When_to_Trust|nguồn]]; giới hạn của [[Radar — Khung TTS-Route điều hướng tính toán Test-Time Scaling thích ứng theo truy vấn|test-time scaling]] trong [[Radar — Công cụ và Framework phát triển AI|GUI]] grounding [[2026-11-21_radar_ScaleDiag_Diagnosing_the_Limit|nguồn]]; can thiệp theo ứng viên cho agent chạy cục bộ (CANDID) [[2026-11-21_radar_CANDID_Candidate-Driven_Interv|nguồn]].
- Môi trường huấn luyện: PhoneWorld dựng môi trường điện thoại kiểm chứng được từ quỹ đạo app thật [[2026-11-21_radar_PhoneWorld_From_Real-App_Traje|nguồn]].
- Chạy trên máy cá nhân: đo UI-TARS trên OSWorld bằng độ trễ, token, [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] cho thấy trạng thái phục vụ chiếm [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] hơn cả trọng số [[2026-12-03_radar_Beyond_Binary_Benchmarks_Telem|nguồn]].
- SparseGUI dùng attention thưa học được để giữ chi tiết ảnh màn hình cũ với chi phí thấp [[2026-12-03_radar_SparseGUI_Accelerating_Long-Ho|nguồn]]; CUAnything biến bài thi agent dạng API thành môi trường giao diện đồ hoạ [[2026-12-03_radar_CUAnything_Turning_Programmati|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Agent điều khiển máy tính, web và điện thoại (chi tiết)|Agent điều khiển máy tính, web và điện thoại — chi tiết]]

## Nguồn (10)
- [[2026-12-03_radar_CUAnything_Turning_Programmati|CUAnything: Turning Programmatic Workflows into Computer-Use Environments]] · [link](https://arxiv.org/abs/2612.02927) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_SparseGUI_Accelerating_Long-Ho|SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention]] · [link](https://arxiv.org/abs/2612.02762) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Beyond_Binary_Benchmarks_Telem|Beyond Binary Benchmarks: Telemetry-Grounded Evaluation of On-Device Computer-Using Agents]] · [link](https://arxiv.org/abs/2612.02758) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_One_Step_Four_Clocks_How_GUI_A|One Step, Four Clocks: How GUI Agents Fall Out of Step]] · [link](https://arxiv.org/abs/2611.31522) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Vanguard_Knowing_When_to_Trust|Vanguard: Knowing When to Trust the Draft in Speculative Vision-Language Agents]] · [link](https://arxiv.org/abs/2611.23917) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_ScaleDiag_Diagnosing_the_Limit|ScaleDiag: Diagnosing the Limits of Test-Time Scaling in GUI Grounding]] · [link](https://arxiv.org/abs/2611.25297) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_PhoneWorld_From_Real-App_Traje|PhoneWorld: From Real-App Trajectories to Dynamic and Verifiable Environments for Phone-Use Agents]] · [link](https://arxiv.org/abs/2605.29486) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_CANDID_Candidate-Driven_Interv|CANDID: Candidate-Driven Intervention for Disciplined Execution in Local Computer-Use Agents]] · [link](https://arxiv.org/abs/2611.24977) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-02_radar_Introducing_MolmoWeb_2_Advanci|Introducing MolmoWeb 2: Advancing open visual web agents with reinforcement learning]] · [link](https://huggingface.co/blog/allenai/molmoweb2) · 📅 Wed, 02 Dec 2026 15:59:23 GMT
- [[2026-12-01_radar_Post-Train_NVIDIA_Nemotron_35_|Post-Train NVIDIA Nemotron 3.5 Super VL for Specialized Computer-Use Agents]] · [link](https://developer.nvidia.com/blog/post-train-nvidia-nemotron-3-5-super-vl-for-specialized-computer-use-agents/) · 📅 2026-11-30T17:48:41Z