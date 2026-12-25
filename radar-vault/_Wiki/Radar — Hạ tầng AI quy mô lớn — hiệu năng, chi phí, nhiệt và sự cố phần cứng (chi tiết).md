---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-15
---

# Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng]] · 8 nguồn · 🗓 2026-12-15

## Tổng hợp đầy đủ

Tin và nghiên cứu về datacenter AI: điểm chuẩn hiệu năng, vận hành, chi phí và độ bền phần cứng.

- Năng lực bị bỏ phí trong hạ tầng suy luận AI: theo hạch toán đầy đủ, khấu hao vốn chiếm 87,3% chi phí mỗi token còn điện chỉ 3,7% — gom nhu cầu để thu hồi giá trị. [[2026-11-27_radar_Stranded_Compute_in_AI_Inferen|nguồn]]
- GreenDynaMix: suy luận MoE LLM với độ chính xác hỗn hợp động nhận biết nhiệt — suy luận liên tục sinh nhiệt làm silicon lão hoá nhanh, giảm [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|độ tin cậy GPU]]. [[2026-11-27_radar_GreenDynaMix_Thermal-Aware_Dyn|nguồn]]
- HardwareDx: hệ mô hình đồ thị nền cho sửa chữa máy trong datacenter — lỗi phần cứng ở cụm AI siêu lớn có thể làm đình trệ job huấn luyện trị giá hàng triệu USD. [[2026-11-21_radar_HardwareDx_A_Foundational_Grap|nguồn]]
- [[NVIDIA]] Mission Control [[Radar — Chính sách và Quản lý AI|quản lý AI]] factory [[Radar — Hạ tầng bán dẫn, Làm mát & Trung tâm dữ liệu (Semiconductor, Cooling & Data Cent|làm mát]] bằng chất lỏng ([[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|Vera Rubin NVL72]]): phối hợp tính toán, điện và làm mát; xử lý rò rỉ cần dừng tải, cô lập node, điều khiển mạch điện và van. [[2026-11-26_radar_Manage_Liquid-Cooled_AI_Factor|nguồn]]
- [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|MLPerf]] Training v6.1: kiến trúc [[Radar — Hệ sinh thái Phần cứng & Tính toán hiệu năng cao của NVIDIA|NVIDIA Vera]] Rubin ra mắt và thắng cả 7 bài; [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng|Vera Rubin NVL72]] nhanh tới 2 lần [[Radar — Nvidia- Từ chip sang mô hình AI và chiến lược đầu tư|Blackwell]] Ultra. [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Achiev|nguồn]]
- MLPerf Endpoints v1.0 (đo suy luận agentic: coding, workflow doanh nghiệp): NVIDIA Vera Rubin NVL72 dẫn đầu. [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Leads_|nguồn]]

**🔄 Bổ sung 2026-12-15:**
Nvidia công bố hệ thống Vera Rubin kết hợp với phần mềm TensorRT LLM đã lập kỷ lục tốc độ trong kỳ kiểm thử MLPerf Training v6.1 ở benchmark GRPO (Học tăng cường). Bài thi mới do MLCommons thiết kế nhằm đánh giá năng lực của hệ thống trong việc tạo ra các giải pháp cho bài toán kỹ thuật phần mềm, chấm điểm và sử dụng điểm số đó để tự cải thiện. Trong cấu hình 64 GPU, hệ thống của Nebius hoàn thành bài kiểm thử trong 24,82 phút, trong khi cấu hình 56 GPU của Nvidia mất 28,47 phút. TensorRT LLM đóng vai trò then chốt khi xử lý công đoạn sinh câu trả lời (chiếm hơn nửa thời gian mỗi lượt), cung cấp các giao diện lập trình cho phép tạm dừng/tái hoạt động quá trình sinh nội dung và cập nhật trọng số mô hình ngay trong lúc vận hành.

---

## Nguồn (8)
- [[2026-12-15_radar_Nvidia_software_helps_Vera_Rub|Nvidia software helps Vera Rubin set fastest MLPerf times at three GPU sizes]] · [link](https://www.aiaffairs.com/technology/nvidia-tensorrt-llm-mlperf-vera-rubin-training/) · 📅 Mon, 14 Dec 2026 19:35:57 +0000
- [[2026-12-15_radar_NVIDIA_TensorRT_LLM_Delivers_F|NVIDIA TensorRT LLM Delivers Fastest MLPerf v6.1 RL Training on NVIDIA Vera Rubin]] · [link](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin/) · 📅 2026-12-09T19:27:30Z
- [[2026-11-27_radar_Stranded_Compute_in_AI_Inferen|Stranded Compute in AI Inference Workloads: Recovering Value Through Demand Aggregation]] · [link](https://arxiv.org/abs/2611.31654) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_GreenDynaMix_Thermal-Aware_Dyn|GreenDynaMix: Thermal-Aware Dynamic Mixed-Precision MoE LLM Inference Systems]] · [link](https://arxiv.org/abs/2611.31737) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HardwareDx_A_Foundational_Grap|HardwareDx: A Foundational Graph Model System for Datacenter Machine Repairs]] · [link](https://arxiv.org/abs/2611.23398) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-26_radar_Manage_Liquid-Cooled_AI_Factor|Manage Liquid-Cooled AI Factories with NVIDIA Mission Control]] · [link](https://developer.nvidia.com/blog/manage-liquid-cooled-ai-factories-with-nvidia-mission-control/) · 📅 2026-11-25T22:56:39Z
- [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Achiev|NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1]] · [link](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/) · 📅 2026-11-18T16:18:38Z
- [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Leads_|NVIDIA Vera Rubin NVL72 Leads Agentic Inference Performance on MLPerf Endpoints v1.0]] · [link](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-leads-agentic-inference-performance-on-mlperf-endpoints-v1-0/) · 📅 2026-11-16T15:23:36Z