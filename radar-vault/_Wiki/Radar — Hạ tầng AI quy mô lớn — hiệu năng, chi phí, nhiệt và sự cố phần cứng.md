---
type: note
aliases:
- Vera Rubin NVL72
- MLPerf
- AI factory
- chi phí suy luận
- độ tin cậy GPU
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-13'
---

# Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng

> 📄 Thông tin · 6 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- MLPerf: kiến trúc Vera Rubin ra mắt ở Training v6.1, thắng cả 7 bài, NVL72 nhanh tới 2 lần Blackwell Ultra [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Achiev|nguồn]]; dẫn đầu MLPerf Endpoints v1.0 đo suy luận agentic [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Leads_|nguồn]].
- Vận hành AI factory: [[NVIDIA]] Mission Control phối hợp tính toán, điện, [[Radar — Hạ tầng bán dẫn, Làm mát & Trung tâm dữ liệu (Semiconductor, Cooling & Data Cent|làm mát]] chất lỏng và xử lý rò rỉ [[2026-11-26_radar_Manage_Liquid-Cooled_AI_Factor|nguồn]]; HardwareDx dùng mô hình đồ thị để sửa máy — một máy hỏng có thể làm đình trệ job huấn luyện hàng triệu USD [[2026-11-21_radar_HardwareDx_A_Foundational_Grap|nguồn]].
- Kinh tế suy luận: khấu hao vốn chiếm 87,3% chi phí mỗi token, điện chỉ 3,7% — gom nhu cầu để không bỏ phí năng lực [[2026-11-27_radar_Stranded_Compute_in_AI_Inferen|nguồn]].
- Nhiệt và tuổi thọ: GreenDynaMix điều chỉnh độ chính xác theo nhiệt độ GPU khi suy luận MoE liên tục [[2026-11-27_radar_GreenDynaMix_Thermal-Aware_Dyn|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng (chi tiết)|Hạ tầng AI quy mô lớn — hiệu năng, chi phí, nhiệt và sự cố phần cứng — chi tiết]]

## Nguồn (6)
- [[2026-11-27_radar_Stranded_Compute_in_AI_Inferen|Stranded Compute in AI Inference Workloads: Recovering Value Through Demand Aggregation]] · [link](https://arxiv.org/abs/2611.31654) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_GreenDynaMix_Thermal-Aware_Dyn|GreenDynaMix: Thermal-Aware Dynamic Mixed-Precision MoE LLM Inference Systems]] · [link](https://arxiv.org/abs/2611.31737) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_HardwareDx_A_Foundational_Grap|HardwareDx: A Foundational Graph Model System for Datacenter Machine Repairs]] · [link](https://arxiv.org/abs/2611.23398) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-26_radar_Manage_Liquid-Cooled_AI_Factor|Manage Liquid-Cooled AI Factories with NVIDIA Mission Control]] · [link](https://developer.nvidia.com/blog/manage-liquid-cooled-ai-factories-with-nvidia-mission-control/) · 📅 2026-11-25T22:56:39Z
- [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Achiev|NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1]] · [link](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/) · 📅 2026-11-18T16:18:38Z
- [[2026-11-21_radar_NVIDIA_Vera_Rubin_NVL72_Leads_|NVIDIA Vera Rubin NVL72 Leads Agentic Inference Performance on MLPerf Endpoints v1.0]] · [link](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-leads-agentic-inference-performance-on-mlperf-endpoints-v1-0/) · 📅 2026-11-16T15:23:36Z

## Liên quan
- [[Radar — Hạ tầng dữ liệu và phần cứng AI]]