---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-09
---

# Tối ưu hoá kiến trúc, quy trình và học máy cho hệ thống AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá kiến trúc, quy trình và học máy cho hệ thống AI Agent]] · 12 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Lý thuyết về [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|hệ thống Agent]] đang chứng minh rằng "càng lớn không phải lúc nào cũng càng tốt". Phân tích dưới góc độ Nút thắt Thông tin (Information Bottleneck) giải thích rằng ưu thế của Multi-Agent Systems (MAS) nằm ở khả năng nén ngữ cảnh địa phương; nếu băng thông truyền tin vô hạn, MAS không có ưu thế hơn Single-Agent. Trong khía cạnh an toàn guardrail, nền tảng *YPipe* chứng minh mô hình SLM 0.8B kết hợp kiểm minh ký hiệu (symbolic verification) đạt kết quả vượt trội hơn hẳn các mô hình khổng lồ 671B vốn thường bị giảm khả năng từ chối khi quy mô tham số tăng.

Đối với quy trình RAG phức tạp, *REMEDY-RAG* giới thiệu cơ chế 3 giai đoạn (Khám phá, Xác minh, Lắp ráp) để tránh việc tái sử dụng quy trình gây phản tác dụng, giúp tiết kiệm 80.1% chi phí huấn luyện. Đối với các agent nhỏ dùng công cụ, nghiên cứu về RLVR phát hiện ra rằng việc huấn luyện RL đơn lượt (single-turn) hoàn toàn mù màu trước các lỗi lặp lại trong thực tế; việc chuyển sang rollout đa lượt (multi-turn GRPO) giúp mô hình 2B đạt hiệu suất 58.7%, tương đương mô hình 4B. Các nghiên cứu khác như *Kintsugi* (sửa đổi KB trắng thay vì sửa trọng số), *IMPACT* (đo lường hiệu ứng thay thế mô hình đơn lẻ trong workflow), hay *ML Compass* (thu hẹp khoảng cách giữa điểm benchmark và giá trị triển khai thực tế) đang đặt nền móng cho việc tối ưu hoá [[AI Agent]] một cách bài bản.

---

## Nguồn (12)
- [[2026-12-09_radar_When_Do_Multi-Agent_Systems_He|When Do Multi-Agent Systems Help? An Information Bottleneck Perspective]] · [link](https://arxiv.org/abs/2607.16133) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_When_Better_AI_Negotiators_Mak|When Better AI Negotiators Make Worse Markets]] · [link](https://arxiv.org/abs/2612.11839) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Orthogonal_Scaling_in_Agentic_|Orthogonal Scaling in Agentic AI: Why a 0.8B Small Language Model in the YPipe Full-Stack Neuro-Symbolic AI Platform Outperforms 70B-671B LLMs on Safety Guardrails]] · [link](https://arxiv.org/abs/2612.11826) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Not_Every_Workflow_Helps_Disco|Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG]] · [link](https://arxiv.org/abs/2612.11788) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Not_All_Code_Is_Equal_A_Data-C|Not All Code Is Equal: A Data-Centric Study of Code Complexity and LLM Reasoning]] · [link](https://arxiv.org/abs/2601.21894) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_ML_Compass_Navigating_Capabili|ML Compass: Navigating Capability, Cost, and Compliance Trade-offs in AI Model Deployment]] · [link](https://arxiv.org/abs/2512.23487) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Learning_When_to_Release_Revis|Learning When to Release, Revise, or Escalate Language Model Decisions with CRDO-AC Architecture]] · [link](https://arxiv.org/abs/2612.11820) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_IMPACT_Measuring_Conditional_W|IMPACT: Measuring Conditional Workflow Responses to Single-Span Model Substitution in Stateful LLM Agents]] · [link](https://arxiv.org/abs/2612.11747) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_When_the_Loop_Closes_Diagnosin|When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents]] · [link](https://arxiv.org/abs/2612.11854) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Outperforming_Imperfect_Demons|Outperforming Imperfect Demonstrator: Investigating Preference Integration in Adversarial Imitation Learning]] · [link](https://arxiv.org/abs/2612.11761) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Learning_Explicit_Behavioral_M|Learning Explicit Behavioral Models with Adaptive Questions and World-Model Probes]] · [link](https://arxiv.org/abs/2606.07127) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Kintsugi_Learning_Policies_by_|Kintsugi: Learning Policies by Repairing Executable Knowledge Bases]] · [link](https://arxiv.org/abs/2605.09487) · 📅 Wed, 09 Dec 2026 00:00:00 -0500