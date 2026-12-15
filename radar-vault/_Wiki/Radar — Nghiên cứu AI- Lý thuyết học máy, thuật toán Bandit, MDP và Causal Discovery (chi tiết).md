---
type: note
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-15'
---

# Nghiên cứu AI: Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu AI- Lý thuyết học máy, thuật toán Bandit, MDP và Causal Discovery]] · 7 nguồn · 🗓 2026-07-13

## Tổng hợp đầy đủ

Các nghiên cứu lý thuyết nền tảng của học máy tập trung vào việc tối ưu hóa quyết định tuần tự, học tương phản và suy luận nhân quả dưới các điều kiện không chắc chắn hoặc thiếu thông tin.

Trong bài toán định tuyến LLM (LLM Routing), nghiên cứu về Contextual Bandit giới thiệu hai thiết kế: trộn phần thưởng kết hợp (coupled reward-mixing) và trộn dự đoán tách biệt (decoupled prediction-mixing). Phương pháp này giúp tăng hiệu quả lấy mẫu và tối ưu hóa sự đánh đổi giữa độ chính xác và chi phí vận hành LLM bằng cách tận dụng các tín hiệu phần thưởng phụ trợ từ mô hình học máy.

Đối với các quyết định có thông tin bị che khuất, thuật toán TOFU-POV chứng minh rằng có thể đạt được mức độ hối tiếc (regret) cận tuyến tính $\sqrt{T}$ trong bài toán Stochastic Linear Bandit bằng cách ước lượng không gian con hành động ẩn từ các hành động bị che một phần, mở ra ứng dụng trong y tế và hệ thống gợi ý nơi thông tin mô tả đầy đủ rất tốn kém để thu thập.

Về mặt lý thuyết học tương phản, nghiên cứu về hàm mất mát InfoNCE thiết lập một liên kết toán học mới chứng minh rằng rủi ro tổng thể với $k$ mẫu âm sẽ tiệm cận với entropy chéo kỳ vọng ở mức độ $O(1/k)$, đồng thời đưa ra một cận liên tục mới giúp giải thích sự ổn định của sai số tổng quát hóa khi $k$ tăng dần.

Nghiên cứu về GUMDPs (Quá trình quyết định Markov tiện ích tổng quát) mở rộng khung làm việc này để tích hợp các mục tiêu nhận biết rủi ro (sử dụng độ đo rủi ro entropic - ERM). Nhóm tác giả chứng minh thuật toán dựa trên MCTS có thể giải quyết hiệu quả các bài toán này với độ chính xác mong muốn.

Cuối cùng, nghiên cứu về khám phá nhân quả Bayes chỉ ra một ngưỡng tương quan tới hạn mà vượt qua ngưỡng đó, hàm điểm số sẽ thiên vị các đồ thị có cạnh giả giữa các biến bị nhiễu ẩn, đồng thời ngưỡng này giảm dần khi kích thước mẫu tăng lên. Ngoài ra, mô hình QTOW (Quantum Tug-of-War) đề xuất một cách tiếp cận cơ học lượng tử để giải thích tính phụ thuộc ngữ cảnh trong ra quyết định của con người, giúp tiết kiệm bộ nhớ lưu trữ trạng thái so với các mô hình xác suất cổ điển; và nghiên cứu Adaptive Bayes chứng minh một đồng nhất thức kế toán thông tin chính xác cho phép phân rã hối tiếc tích lũy theo thời gian thực tế (intrinsic time).

---

## Nguồn (7)
- [[2026-07-13_radar_Correlation-Aware_Contextual_B|Correlation-Aware Contextual Bandits with Surrogate Rewards for LLM Routing]] · [link](https://arxiv.org/abs/2607.09015) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Similarity_search_generalisati|Similarity search generalisation in contrastive learning with InfoNCE loss]] · [link](https://arxiv.org/abs/2607.09405) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Stochastic_Linear_Bandits_with|Stochastic Linear Bandits with Partially Observed Actions]] · [link](https://arxiv.org/abs/2607.08971) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Risk-Aware_General-Utility_Mar|Risk-Aware General-Utility Markov Decision Processes]] · [link](https://arxiv.org/abs/2607.09298) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_How_Does_Bayesian_Causal_Disco|How Does Bayesian Causal Discovery Fail? Characterising Structural Consequences in Linear Gaussian Networks under Latent Confounding]] · [link](https://arxiv.org/abs/2607.09449) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Minimal_Decision_Dynamics_and_|Minimal Decision Dynamics and Contextual Probability: A Quantum Tug-of-War Model]] · [link](https://arxiv.org/abs/2601.10034) · 📅 Mon, 13 Jul 2026 00:00:00 -0400
- [[2026-07-13_radar_Adaptive_Bayes_exactly_tracks_|Adaptive Bayes exactly tracks information over intrinsic time]] · [link](https://arxiv.org/abs/2607.08789) · 📅 Mon, 13 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Mô hình hóa sự kết hợp giữa ngôn ngữ và trải nghiệm trong học tăng cường]]
- [[Radar — An toàn AI, Vượt rào và Khả năng Giải thích]]