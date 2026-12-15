---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt]] · 8 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

[[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Đánh giá AI]] Agent đang chuyển hướng từ các câu hỏi đơn lượt sang các hệ thống benchmark mô phỏng môi trường thực tế, phức tạp và kháng gian lận:

1. **Môi trường Doanh nghiệp & [[Radar — Quản trị và an toàn AI|Quy định]]**: **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|ORGWorld]]** thử thách agent hoàn thành công việc của một ngày 9 tiếng tại công ty. Claude Fable 5.2 đạt tỷ lệ giải quyết cao nhất (69,6%), trong khi 13/18 mô hình frontier đạt dưới 20%. **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|BankGateBench]]** đưa 65 [[Radar — Quản trị và an toàn AI|quy định]] ngân hàng thực tế vào để kiểm tra xem agent có biết lúc nào cần leo thang (escalate) tác vụ cho nhân viên ngân hàng xử lý hay không; mô hình tốt nhất chỉ giải được 46,6% các tập kịch bản.
2. **Game & Tương tác Giọng nói**: **GameStation** gồm 130 tác vụ trên 9 tựa game hiện đại, đòi hỏi lập kế hoạch không gian và điều khiển cảm giác-vận động qua hàng nghìn vòng tương tác. **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|AudioAgentBench]]** dùng 221 lượt âm thanh thu sẵn để đánh giá chính xác khả năng gọi công cụ và theo dõi trạng thái của các voice agent, chỉ ra độ chính xác gọi tool giảm tới 40,5 điểm phần trăm khi cuộc gọi kéo dài.
3. **Độ tin cậy của Đánh giá (Meta-Evaluation)**: **TraceWitness** chỉ ra rằng suy luận CoT tái tạo dù giống về ngữ nghĩa nhưng chỉ khôi phục được 16,21% các bước thực thi thực tế. **RubricRobustness** tiết lộ các LLM Judge rất dễ bị lừa khi thêm các câu vô hại (irrelevant addition) vào câu trả lời. **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|KACoBench]]** đo lường năng lực của agent trong việc tối ưu phần cứng ở 3 cấp độ (mô-đun, vận hành cục bộ, mô hình).

---

## Nguồn (8)
- [[2026-12-04_radar_TraceWitness_Evidence-Grounded|TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions]] · [link](https://arxiv.org/abs/2612.05074) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_RubricRobustness_Evaluating_th|RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations]] · [link](https://arxiv.org/abs/2612.05184) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ORGWorld_Benchmarking_AI_Agent|ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments]] · [link](https://arxiv.org/abs/2612.04464) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_KACoBench_Kernel-Algorithm_Co-|KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference]] · [link](https://arxiv.org/abs/2612.05286) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_How_to_Create_a_Benchmark_Benc|How to Create a Benchmark: Benchmark Best Practices in the Agentic Era]] · [link](https://arxiv.org/abs/2612.05127) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_GameStation_Benchmarking_Multi|GameStation: Benchmarking Multimodal Agents on Long-Horizon Modern Games]] · [link](https://arxiv.org/abs/2612.05164) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_BankGateBench_A_Regulation-Gro|BankGateBench: A Regulation-Grounded Benchmark for Human Escalation in Banking Agents]] · [link](https://arxiv.org/abs/2612.04538) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_AudioAgentBench_Evaluating_Mul|AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks]] · [link](https://arxiv.org/abs/2612.04598) · 📅 Fri, 04 Dec 2026 00:00:00 -0500