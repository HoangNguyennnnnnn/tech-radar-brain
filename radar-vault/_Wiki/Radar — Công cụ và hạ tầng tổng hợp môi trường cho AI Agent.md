---
aliases:
- ToolVisor
- MetaEnv
- RefCompiler
- RPOS
- NVIDIA cuOpt
- DSA
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
type: note
updated: 2026-12-15
---

# Công cụ và hạ tầng tổng hợp môi trường cho AI Agent

> 📈 Xu hướng · 7 nguồn · 🗓 🆕 Mới 2026-12-15

## Điểm chính

- ToolVisor của Microsoft ảo hóa giao diện công cụ cho 713 công cụ tại Copilot Tuning, nâng tỷ lệ vượt qua bài kiểm tra tinh chỉnh mô hình từ 66.7% lên 83.3%.
- MetaEnv tự động hóa việc tổng hợp 779 môi trường thực thi phức tạp bằng meta-agent, giúp agent huấn luyện tăng ít nhất 11.4 điểm hiệu suất.
- DSA (Demand-Sensitive Acquisition) tối ưu chi phí quyết định khi nào agent nên đóng gói nhiệm vụ thành công cụ dùng lại (reusable tool).
- RefCompiler biên dịch đặc tả khai báo trên các tham chiếu dữ liệu ẩn (opaque data handles), đạt độ trung thực số liệu 97.9% và giảm đến 99.3% token ngữ cảnh.
- RPOS trích xuất các kỹ năng thứ tự một phần (partial-order skills) từ vết hoạt động của agent, giảm 86.97% lượng token truy vấn trực tuyến trên $\tau$ 3-Retail.
- Kỹ năng Discovery MIP trên NVIDIA cuOpt cho phép coding agent tự phát hiện và tối ưu thuật toán quy hoạch tuyến tính số nguyên tái sử dụng được.
- Nghiên cứu từ Bài 31 chỉ ra rằng hiệu chỉnh truy xuất công cụ (retriever [[Radar — Khung Hiệu chỉnh Độ Tin cậy C2Align Cho LLM Agent Trong Dự đoán Lâm sàng|calibration]]) vượt qua được cổng đánh giá dữ liệu out-of-fold, trong khi hiệu chỉnh lắp ghép ngữ cảnh lại thất bại trên các LLM nhỏ.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công cụ và hạ tầng tổng hợp môi trường cho AI Agent (chi tiết)|Công cụ và hạ tầng tổng hợp môi trường cho AI Agent — chi tiết]]

## Nguồn (7)
- [[2026-12-15_radar_When_Should_Agents_Build_Reusa|When Should Agents Build Reusable Tools?]] · [link](https://arxiv.org/abs/2612.17463) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_ToolVisor_Interface_Virtualiza|ToolVisor: Interface Virtualization for Speculative Tool Execution by AI Agents]] · [link](https://arxiv.org/abs/2612.17637) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Selective_Tool-Context_Calibra|Selective Tool-Context Calibration for MCP Agents]] · [link](https://arxiv.org/abs/2612.17474) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_Discover_Reusable_MIP_Algorith|Discover Reusable MIP Algorithms with Coding Agents and NVIDIA cuOpt]] · [link](https://developer.nvidia.com/blog/discover-reusable-mip-algorithms-with-coding-agents-and-nvidia-cuopt/) · 📅 2026-12-11T21:18:10Z
- [[2026-12-15_radar_Learning_Reusable_Partial-Orde|Learning Reusable Partial-Order Skills from Agent Traces]] · [link](https://arxiv.org/abs/2612.17451) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_RefCompiler_Compiling_Declarat|RefCompiler: Compiling Declarative Specifications over Opaque Data References for Tool-Augmented LLM Agents]] · [link](https://arxiv.org/abs/2612.18054) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_MetaEnv_Scaling_World_Complexi|MetaEnv: Scaling World Complexity in Tool Environment Synthesis]] · [link](https://arxiv.org/abs/2612.17495) · 📅 Mon, 14 Dec 2026 00:00:00 -0500