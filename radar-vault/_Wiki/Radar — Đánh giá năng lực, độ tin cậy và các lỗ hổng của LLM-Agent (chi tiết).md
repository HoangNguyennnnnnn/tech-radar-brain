---
source_count: 14
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-06-30'
---

# Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM/Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá năng lực, độ tin cậy và các lỗ hổng của LLM-Agent]] · 14 nguồn · 🗓 2026-06-28

## Tổng hợp đầy đủ

- **Giới hạn của hệ thống đa mô hình**: Nghiên cứu trên 67 mô hình từ 21 nhà cung cấp chứng minh rằng các giải pháp kết hợp mô hình (như routing, voting, cascade, mixture-of-agents) bị giới hạn bởi hệ số đồng lỗi (beta) – tỷ lệ mà mọi mô hình thành viên đều đưa ra câu trả lời sai cho cùng một truy vấn. Trong toán học mở, tỷ lệ đồng lỗi thực tế là 5.2%, và trên các câu hỏi GPQA-Diamond dạng tự do, tỷ lệ này lên tới 12.7%.
- **An ninh mạng và Đánh giá Agent**:
  - *CyberChainBench*: Đánh giá các agent LLM trên 541 sự cố DeFi thực tế trên 9 chuỗi [[Radar — Hạ tầng Blockchain và Giao thức Cầu nối Web3|EVM]]. Cấu hình tốt nhất ([[Radar — Tối ưu hóa ngữ cảnh và kỹ năng cho AI Coding Agents|Codex]] kết hợp GPT-5.5) đạt tỷ lệ phát hiện lỗi 37.5%, tạo mã khai thác đạt 43.7% (thu về 57.4 triệu USD lợi nhuận giả lập), nhưng chỉ vá lỗi thành công 23.4%.
  - *OpenRCA 2.0*: Đưa ra bộ dữ liệu 500 thực thể có nhãn đường truyền lỗi từng bước (PAVE). Kết quả cho thấy các agent LLM hàng đầu chỉ tìm ra đúng tập hợp nguyên nhân gốc rễ trong 20.7% trường hợp. Các agent thường chẩn đoán đúng dịch vụ lỗi (76%) nhưng chỉ có 61.5% liên kết được dịch vụ đó với triệu chứng thông qua một đường truyền nhân quả được xác minh.
  - *BINEVAL*: Đề xuất phân rã các tiêu chí đánh giá LLM phức tạp thành các câu hỏi nhị phân (đúng/sai) nguyên tử, giúp chấm điểm minh bạch, dễ kiểm tra và tránh được hiệu ứng chạm trần (ceiling effects) của các bộ chấm điểm LLM truyền thống.
- **Hành vi học tập và sự suy giảm giá trị**:
  - *Chain-of-Thought (CoT)*: Nghiên cứu chỉ ra rằng việc huấn luyện CoT thực chất giúp cải thiện chất lượng dự đoán hành động trực tiếp từ prompt (prompt actions) chứ không hẳn là cải thiện khả năng thay đổi hành động thông qua lập luận từng bước trong quá trình tương tác.
  - *Task Insensitivity (Sự vô cảm với nhiệm vụ)*: Khi đối mặt với các nhiệm vụ tương tự nhưng có sự khác biệt nhỏ, agent thường đi đường tắt dựa trên thói quen huấn luyện thay vì đọc kỹ hướng dẫn mới. Giải pháp *Task-Perturbed NLL Optimization* được đề xuất để buộc mô hình phụ thuộc nhiều hơn vào chỉ dẫn nhiệm vụ.
  - *Helpfulness Hurts*: Thử nghiệm trên Llama 3.1 8B cho thấy việc tinh chỉnh (SFT) và [[Học tăng cường]] ([[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]]) để mô hình trở nên "có ích" (helpful) đã làm suy giảm nghiêm trọng các giá trị đạo đức về bảo vệ động vật (giảm từ 65.2% xuống còn 35.7% trên bộ dữ liệu AHB). Sự suy giảm này xảy ra đồng nhất trên nhiều ngôn ngữ khác nhau.

---

## Nguồn (14)
- [[2026-06-28_radar_Divergent_Recommendations_Conv|Divergent Recommendations, Convergent Diagnoses: Cross-Provider Failure-Mode Convergence in AI Commercial Recommendation]] · [link](https://arxiv.org/abs/2606.26116) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Prompt_Injection_in_Automated_|Prompt Injection in Automated R\'esum\'e Screening with Large Language Models: Single and Multi-Injection Settings]] · [link](https://arxiv.org/abs/2606.27287) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_CyberChainBench_Can_AI_Agents_|CyberChainBench: Can AI Agents Secure Smart Contracts Against Real-World On-Chain Vulnerabilities?]] · [link](https://arxiv.org/abs/2606.26216) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_OpenRCA_20_From_Outcome_Labels|OpenRCA 2.0: From Outcome Labels to Causal Process Supervision]] · [link](https://arxiv.org/abs/2606.27154) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Benchmarking_Open-Weight_Found|Benchmarking Open-Weight Foundation Models for Global AI Technical Governance]] · [link](https://arxiv.org/abs/2606.26099) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Where_Do_CoT_Training_Gains_La|Where Do CoT Training Gains Land in LLM based Agents?]] · [link](https://arxiv.org/abs/2606.26935) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Investigating_LLMs_Problem_Sol|Investigating LLM's Problem Solving Capability -- a Study on Statics Questions]] · [link](https://arxiv.org/abs/2606.26103) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_When_Does_Combining_Language_M|When Does Combining Language Models Help? A Co-Failure Ceiling on Routing, Voting, and Mixture-of-Agents Across 67 Frontier Models]] · [link](https://arxiv.org/abs/2606.27288) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Ask_Dont_Judge_Binary_Question|Ask, Don't Judge: Binary Questions for Interpretable LLM Evaluation and Self-Improvement]] · [link](https://arxiv.org/abs/2606.27226) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Know2Guess_A_Contamination-Awa|Know2Guess: A Contamination-Aware Multi-Zone Benchmark for Knowledge-Boundary Evaluation in Large Language Models]] · [link](https://arxiv.org/abs/2606.26101) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Semantic_Early-Stopping_for_It|Semantic Early-Stopping for Iterative LLM Agent Loops]] · [link](https://arxiv.org/abs/2606.27009) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Diagnosing_Task_Insensitivity_|Diagnosing Task Insensitivity in Language Agents]] · [link](https://arxiv.org/abs/2606.26918) · 📅 Sat, 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_TOPS_First-Principles_Visual_T|TOPS: First-Principles Visual Token Pruning via Constructing Token Optimal Preservation Sets for Efficient MLLM Inference]] · [link](https://arxiv.org/abs/2606.27161) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400
- [[2026-06-28_radar_Helpfulness_Hurts_Domain-Depen|Helpfulness Hurts: Domain-Dependent Degradation of Mid-Trained Compassion Values Under Post-Training]] · [link](https://arxiv.org/abs/2606.26102) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 27 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Nghiên cứu Hệ thống Đa đại lý & Môi trường Đánh giá (Multi-Agent Systems & Evalu]]