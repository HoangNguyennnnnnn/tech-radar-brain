---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Hạ tầng triển khai AI agent cho doanh nghiệp và nhà máy — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng triển khai AI agent cho doanh nghiệp và nhà máy]] · 3 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Ba tin về hạ tầng để chạy agent ở quy mô doanh nghiệp.

- NVIDIA Factory Operations Blueprint điều phối nhiều [[AI Agent]] điều tra sự cố sản xuất (gom bằng chứng từ nhiều hệ thống, hỏi chuyên gia, phối hợp bước tiếp); bối cảnh: theo Siemens, dừng máy ngoài kế hoạch tốn trung bình 253 triệu USD/năm cho mỗi nhà máy lớn. [[2026-12-03_radar_How_NVIDIA_Factory_Operations_|nguồn]]
- Agent Substrate (hiến tặng cho cộng đồng Kubernetes): agent phần lớn thời gian chỉ chờ (prompt, tool, model) nên 1 Pod/phiên phí bộ nhớ, còn xoá Pod giữa lượt thì cold start nhiều giây và mất trạng thái; RL post-training gặp cùng vấn đề. [[2026-12-03_radar_Agent_Substrate_Advancing_Kube|nguồn]]
- [[NVIDIA]] kiến trúc tham chiếu xử lý dữ liệu cho tải agentic: agent cần dữ liệu doanh nghiệp phân tán (ứng dụng, CSDL, lakehouse), gây áp lực lên nền tảng dữ liệu. [[2026-12-02_radar_Scaling_Data_Processing_for_Ag|nguồn]]

## Nguồn (3)
- [[2026-12-03_radar_How_NVIDIA_Factory_Operations_|How NVIDIA Factory Operations Blueprint Coordinates AI Agents to Investigate Production Issues]] · [link](https://developer.nvidia.com/blog/how-nvidia-factory-operations-blueprint-coordinates-ai-agents-to-investigate-production-issues/) · 📅 2026-12-02T23:13:20Z
- [[2026-12-03_radar_Agent_Substrate_Advancing_Kube|Agent Substrate: Advancing Kubernetes for Agents at Scale]] · [link](https://developer.nvidia.com/blog/agent-substrate-advancing-kubernetes-for-agents-at-scale/) · 📅 2026-12-02T18:30:51Z
- [[2026-12-02_radar_Scaling_Data_Processing_for_Ag|Scaling Data Processing for Agentic Workloads with NVIDIA Reference Architecture]] · [link](https://developer.nvidia.com/blog/scaling-data-processing-for-agentic-workloads-with-nvidia-reference-architecture/) · 📅 2026-12-01T22:06:04Z