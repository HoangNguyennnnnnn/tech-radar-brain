---
type: note
aliases:
- TraceWitness
- RubricRobustness
- ORGWorld
- GameStation
- AudioAgentBench
- BankGateBench
- KACoBench
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
updated: '2026-12-05'
---

# Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt

> 📄 Thông tin · 8 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- **TraceWitness**: Đánh giá tính trung thực trong việc tái cấu trúc [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] (CoT) của agent dựa trên nhật ký thực thi thực tế.
- **RubricRobustness**: Kiểm tra tính nhạy cảm của LLM-as-a-judge đối với các nhiễu loạn câu chữ (phát hiện điểm yếu khi bị thêm thông tin vô hại).
- **ORGWorld**: Bộ benchmark gồm 56 môi trường doanh nghiệp giả lập trong 9 giờ làm việc liên tục không có sự giám sát.
- **GameStation**: Đánh giá multimodal agent trên các tựa game hiện đại với các tác vụ đa chu kỳ dài hàng nghìn bước.
- **AudioAgentBench**: Đánh giá [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|agent giọng nói]] đa lượt tương tác qua các file âm thanh cố định để tránh sai số cascaded error.
- **BankGateBench**: Đánh giá khả năng chuyển giao tác vụ cho con người (human escalation) trong ngành ngân hàng dựa trên luật định.
- **KACoBench**: Đánh giá agent trong việc đồng tối ưu hóa thuật toán và kernel suy luận mạng nơ-ron với 203 trường hợp.
- **Phương pháp luận tạo Benchmark**: Bài tổng quan định hình [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|taxonomy]] 4 trục để thiết kế bộ rubric chuẩn cho era agent.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt (chi tiết)|Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt — chi tiết]]

## Nguồn (8)
- [[2026-12-04_radar_TraceWitness_Evidence-Grounded|TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions]] · [link](https://arxiv.org/abs/2612.05074) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_RubricRobustness_Evaluating_th|RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations]] · [link](https://arxiv.org/abs/2612.05184) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ORGWorld_Benchmarking_AI_Agent|ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments]] · [link](https://arxiv.org/abs/2612.04464) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_KACoBench_Kernel-Algorithm_Co-|KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference]] · [link](https://arxiv.org/abs/2612.05286) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_How_to_Create_a_Benchmark_Benc|How to Create a Benchmark: Benchmark Best Practices in the Agentic Era]] · [link](https://arxiv.org/abs/2612.05127) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_GameStation_Benchmarking_Multi|GameStation: Benchmarking Multimodal Agents on Long-Horizon Modern Games]] · [link](https://arxiv.org/abs/2612.05164) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_BankGateBench_A_Regulation-Gro|BankGateBench: A Regulation-Grounded Benchmark for Human Escalation in Banking Agents]] · [link](https://arxiv.org/abs/2612.04538) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_AudioAgentBench_Evaluating_Mul|AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks]] · [link](https://arxiv.org/abs/2612.04598) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tiến bộ trong Chẩn đoán, Giám sát và Kiểm soát AI Agent]]
- [[Radar — Benchmark mới cho AI agent — điều khiển dài hạn, khoa học, 3D, doanh nghiệp]]
- [[Radar — Benchmark mới cho AI agent — điều khiển dài hạn, khoa học, 3D, doanh nghiệp (chi tiết)]]
- [[Radar — Chuẩn hóa Bộ Đánh giá (Benchmark) cho AI Agent và Mô hình Chuyên biệt]]