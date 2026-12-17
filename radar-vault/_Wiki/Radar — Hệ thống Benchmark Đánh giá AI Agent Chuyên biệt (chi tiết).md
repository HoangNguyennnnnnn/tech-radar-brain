---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt]] · 12 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

[[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Đánh giá AI]] Agent đang chuyển hướng từ các câu hỏi đơn lượt sang các hệ thống benchmark mô phỏng môi trường thực tế, phức tạp và kháng gian lận. Khi các đại lý AI đảm nhận các công việc kéo dài nhiều giờ, nhu cầu về hạ tầng kiểm thử và khả năng tự sửa lỗi ngày càng trở nên cấp thiết:

1. **Môi trường Doanh nghiệp, [[Radar — Quản trị và an toàn AI|Quy định]] & Hạ tầng Kiểm thử Agent**:
   - **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|ORGWorld]]**: Thử thách agent hoàn thành công việc của một ngày 9 tiếng tại công ty. Claude Fable 5.2 đạt tỷ lệ giải quyết cao nhất (69,6%), trong khi 13/18 mô hình frontier đạt dưới 20%.
   - **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|BankGateBench]]**: Đưa 65 [[Radar — Quản trị và an toàn AI|quy định]] ngân hàng thực tế vào để kiểm tra xem agent có biết lúc nào cần leo thang (escalate) tác vụ cho nhân viên ngân hàng xử lý hay không; mô hình tốt nhất chỉ giải được 46,6% các tập kịch bản.
   - **RSI-Index (Novix-Infra)**: Đánh giá khả năng tự cải tiến đệ quy (Recursive Self-Improvement) của mô hình. Qua 728 lượt chạy trên 7 mô hình tiên tiến, Claude Opus 5.5 (60,89 điểm) và Sonnet 5.5 (60,75 điểm) dẫn đầu. Gia tăng thời gian và ngân sách suy luận chỉ mang lại mức tăng trung bình hạn chế nhưng làm thay đổi thứ hạng mô hình; môi trường xác minh độc lập giúp xóa bỏ hoàn toàn hiện tượng rò rỉ đáp án.
   - **MPMMine Leaderboard**: Bảng xếp hạng chuẩn hóa giao thức thử nghiệm khai phá mô hình Quy hoạch Toán học (Mathematical Programming) từ văn bản và dữ liệu, vận hành các thuật toán trong môi trường Docker cách ly để đảm bảo tính tái lập.

2. **Game, Tương tác Giọng nói & Sinh Ảnh Kiến thức**:
   - **GameStation**: Gồm 130 tác vụ trên 9 tựa game hiện đại, đòi hỏi lập kế hoạch không gian và điều khiển cảm giác-vận động qua hàng nghìn vòng tương tác.
   - **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|AudioAgentBench]]**: Dùng 221 lượt âm thanh thu sẵn để đánh giá chính xác khả năng gọi công cụ và theo dõi trạng thái của các voice agent; độ chính xác gọi tool giảm tới 40,5 điểm phần trăm khi cuộc gọi kéo dài.
   - **EvoCanvas**: Khung sinh ảnh kiến thức giải quyết bài toán tạo biểu đồ/đồ thị chính xác từng nút và cạnh nhờ sự phối hợp giữa bộ lập kế hoạch (Planner) và bộ thực thi (Executor), áp dụng cơ chế trích xuất kỹ năng Pareto nhằm tránh suy thoái kỹ năng qua nhiều tập suy luận.

3. **Độ tin cậy của Đánh giá (Meta-Evaluation) & Kỹ thuật Học**:
   - **TraceWitness**: Chỉ ra rằng suy luận CoT tái tạo dù giống về ngữ nghĩa nhưng chỉ khôi phục được 16,21% các bước thực thi thực tế.
   - **RubricRobustness**: Tiết lộ các [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|LLM Judge]] rất dễ bị lừa khi thêm các câu vô hại (irrelevant addition) vào câu trả lời.
   - **[[Radar — Hệ thống Benchmark Đánh giá AI Agent Chuyên biệt|KACoBench]]**: Đo lường năng lực của agent trong việc tối ưu phần cứng ở 3 cấp độ (mô-đun, vận hành cục bộ, mô hình).
   - **UA-PLL (Bài 14)**: Đóng góp giải pháp loại bỏ tích tụ sai số trong bài toán Partial Label Learning bằng kiến trúc Actor-Critic kết hợp lượng hóa độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] Dirichlet.

## Nguồn (12)
- [[2026-12-17_radar_Uncertainty-Aware_Reward_Model|Uncertainty-Aware Reward Modeling for Partial Label Disambiguation]] · [link](https://arxiv.org/abs/2612.23790) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_MPMMine_Leaderboard_a_platform|MPMMine Leaderboard: a platform for systematic evaluation of Mathematical Programming model mining algorithms]] · [link](https://arxiv.org/abs/2612.23039) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_Render_Retrieve_Refine_Test-Ti|Render, Retrieve, Refine: Test-Time Evolution for Structured Visual Generation]] · [link](https://arxiv.org/abs/2612.23069) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_RSI-Index_Large-Scale_Evaluati|RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement]] · [link](https://arxiv.org/abs/2612.23623) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_TraceWitness_Evidence-Grounded|TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions]] · [link](https://arxiv.org/abs/2612.05074) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_RubricRobustness_Evaluating_th|RubricRobustness: Evaluating the Sensitivity of Rubrics-Based Benchmarks to Simple Perturbations]] · [link](https://arxiv.org/abs/2612.05184) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ORGWorld_Benchmarking_AI_Agent|ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments]] · [link](https://arxiv.org/abs/2612.04464) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_KACoBench_Kernel-Algorithm_Co-|KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference]] · [link](https://arxiv.org/abs/2612.05286) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_How_to_Create_a_Benchmark_Benc|How to Create a Benchmark: Benchmark Best Practices in the Agentic Era]] · [link](https://arxiv.org/abs/2612.05127) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_GameStation_Benchmarking_Multi|GameStation: Benchmarking Multimodal Agents on Long-Horizon Modern Games]] · [link](https://arxiv.org/abs/2612.05164) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_BankGateBench_A_Regulation-Gro|BankGateBench: A Regulation-Grounded Benchmark for Human Escalation in Banking Agents]] · [link](https://arxiv.org/abs/2612.04538) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_AudioAgentBench_Evaluating_Mul|AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks]] · [link](https://arxiv.org/abs/2612.04598) · 📅 Fri, 04 Dec 2026 00:00:00 -0500