---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Agent điều khiển máy tính, web và điện thoại — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent điều khiển máy tính, web và điện thoại]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tin và nghiên cứu về agent dùng máy tính, trình duyệt và điện thoại.

- [[Radar — Agent điều khiển máy tính, web và điện thoại|GUI agent]] chọn đúng hành động vẫn thất bại vì giao diện thay đổi trong lúc suy nghĩ: mô hình hoá 4 'đồng hồ' — môi trường đổi, quan sát có, quyết định chốt, hành động thực thi. [[2026-11-27_radar_One_Step_Four_Clocks_How_GUI_A|nguồn]]
- Vanguard: biết khi nào tin bản nháp của mô hình nhỏ trong agent thị giác–ngôn ngữ đầu cơ theo bước (duyệt web, điều khiển điện thoại, hành động trong nhà) để giảm độ trễ và chi phí. [[2026-11-21_radar_Vanguard_Knowing_When_to_Trust|nguồn]]
- ScaleDiag: chẩn đoán giới hạn của [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|test-time]] scaling trong [[Radar — Công cụ và Framework phát triển AI|GUI]] grounding (ánh xạ ảnh chụp màn hình + chỉ dẫn thành toạ độ phần tử). [[2026-11-21_radar_ScaleDiag_Diagnosing_the_Limit|nguồn]]
- [[Radar — Agent điều khiển máy tính, web và điện thoại|PhoneWorld]]: từ quỹ đạo app thật dựng môi trường động, kiểm chứng được cho agent điều khiển điện thoại — app thật khó reset, khó mở rộng an toàn. [[2026-11-21_radar_PhoneWorld_From_Real-App_Traje|nguồn]]
- CANDID: can thiệp dựa trên ứng viên để agent dùng máy tính chạy cục bộ thực thi có kỷ luật, tin cậy hơn khi tài nguyên hạn chế. [[2026-11-21_radar_CANDID_Candidate-Driven_Interv|nguồn]]
- Ai2 ra MolmoWeb 2: họ agent web thị giác mở huấn luyện bằng RL, làm được tác vụ duyệt web dài; công bố báo cáo kỹ thuật, mô hình, dữ liệu, mã, demo. [[2026-12-02_radar_Introducing_MolmoWeb_2_Advanci|nguồn]]
- [[NVIDIA]] hướng dẫn post-train [[Radar — Khung tối ưu chi phí trợ lý bán lẻ NVIDIA Nemotron|Nemotron 3.5 Super VL]] thành [[Radar — Agent Điều khiển Máy tính Thời gian Thực|computer-use agent]] chuyên biệt bằng NeMo Gym + NeMo RL trên một workflow trình duyệt, rồi đo hành vi thay đổi ở đâu. [[2026-12-01_radar_Post-Train_NVIDIA_Nemotron_35_|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về agent điều khiển giao diện: môi trường thử, chi phí attention và chạy trên máy cá nhân.

- [[Radar — Agent điều khiển máy tính, web và điện thoại|CUAnything]]: biến bài thi agent dạng API thành môi trường giao diện đồ hoạ để thử agent nhìn màn hình, giữ nguyên tiêu chí chấm [[2026-12-03_radar_CUAnything_Turning_Programmati|nguồn]]
- [[Radar — Agent điều khiển máy tính, web và điện thoại|SparseGUI]]: attention thưa học được giúp agent [[Radar — Công cụ và Framework phát triển AI|GUI]] dài hạn giữ chi tiết ảnh màn hình từ nhiều bước trước mà không tốn chi phí attention đầy đủ [[2026-12-03_radar_SparseGUI_Accelerating_Long-Ho|nguồn]]
- Đo agent điều khiển máy tính chạy trên máy cá nhân ([[Radar — Agent điều khiển máy tính, web và điện thoại|UI-TARS]], [[Radar — Agent điều khiển máy tính, web và điện thoại|OSWorld]]) bằng độ trễ, token, [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] thay vì chỉ đúng/sai; phát hiện 3 nút cổ chai, trong đó trạng thái phục vụ chiếm [[Radar — Tối ưu hóa Phần cứng và Chạy Mô hình Ngôn ngữ Lớn Cục bộ|VRAM]] hơn cả trọng số [[2026-12-03_radar_Beyond_Binary_Benchmarks_Telem|nguồn]]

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