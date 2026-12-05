---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM]] · 11 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

7 bài arXiv lý thuyết về học máy và mô hình ngôn ngữ.

- Bảo đảm thống kê cho việc học tham số của mạch xác suất (probabilistic circuits). [[2026-12-01_radar_Statistical_Guarantees_for_Pro|nguồn]]
- Bộ ước lượng một-bit qua biến đổi [[Radar — Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM|Johnson–Lindenstrauss]] nhanh cân bằng, dùng để nén vector cho CSDL vector và phát hiện gần trùng. [[2026-12-01_radar_One-Bit_Estimators_via_the_Bal|nguồn]]
- PAC học cách lấy mẫu: khía cạnh tính toán của sinh ngôn ngữ trong mô hình 'generation in the limit' của Kleinberg–Mullainathan. [[2026-11-28_radar_PAC_Learning_to_Sample_On_Comp|nguồn]]
- [[Radar — Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM|Product Quantization]] gần tối ưu có chứng minh trong mô hình Zador mở rộng: SVD là phép quay tiền xử lý tối ưu. [[2026-11-27_radar_Provably_Near-Optimal_PQ_in_th|nguồn]]
- Phân cấp chứng chỉ rủi ro cho dự đoán dựa trên biểu diễn — một predictor không đạt yêu cầu chưa chứng minh cả lớp biểu diễn–giải mã đó không đạt. [[2026-11-27_radar_A_Hierarchy_of_Risk_Certificat|nguồn]]
- 'LLM Complexity': nhìn suy luận của LLM qua lăng kính lý thuyết [[Radar — Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM|độ phức tạp tính toán]]. [[2026-11-21_radar_LLM_Complexity_Towards_a_Compu|nguồn]]
- DL101: năng lực biểu diễn của mạng nơ-ron — tổng quan các định lý xấp xỉ phổ quát (Cybenko, Funahashi, Hornik & Leshno). [[2026-11-21_radar_DL101_The_Representation_Capab|nguồn]]

**🔄 Bổ sung 2026-12-04:**
4 bài arXiv (3/12) về lý thuyết mạng nơ-ron và lấy mẫu.

- Chứng minh bộ giải mã kiểu LLaMA (RMSNorm, [[Radar — Kiến trúc mô hình ngôn ngữ — linear attention, bảng n-gram, RoPE, residual|RoPE]], GQA, SwiGLU) được xác định bởi hàm nó tính, chỉ sai khác một nhóm đối xứng tường minh [[2026-12-03_radar_Identifiability_of_LLaMA-style|nguồn]]
- Trong lấy mẫu top-p phân cấp, giữ nhiều đáp án hơn có thể làm giảm độ chính xác một lần rút; ngưỡng p > 1−1/d là chặt khi d ≥ 3 [[2026-12-03_radar_Keeping_More_Answers_Can_Lower|nguồn]]
- Khi nào lớp cưỡng bức ràng buộc ở đầu ra mạng nơ-ron vẫn giữ được năng lực biểu diễn của mạng gốc [[2026-12-03_radar_When_Does_Constraint_Enforceme|nguồn]]
- Giả thuyết: một thành phần then chốt của trí tuệ là mạng nơ-ron ở trạng thái tới hạn, nằm giữa mạng hồi quy dày đặc và mạng ngẫu nhiên [[2026-12-03_radar_A_possible_path_towards_intell|nguồn]]

## Nguồn (11)
- [[2026-12-03_radar_Identifiability_of_LLaMA-style|Identifiability of LLaMA-style decoders]] · [link](https://arxiv.org/abs/2612.02679) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Keeping_More_Answers_Can_Lower|Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling]] · [link](https://arxiv.org/abs/2612.03769) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_When_Does_Constraint_Enforceme|When Does Constraint Enforcement Preserve Expressivity?]] · [link](https://arxiv.org/abs/2612.03017) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_A_possible_path_towards_intell|A possible path towards intelligence]] · [link](https://arxiv.org/abs/2612.02533) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Statistical_Guarantees_for_Pro|Statistical Guarantees for Probabilistic Circuit Parameter Learning]] · [link](https://arxiv.org/abs/2611.35434) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_One-Bit_Estimators_via_the_Bal|One-Bit Estimators via the Balanced Fast Johnson-Lindenstrauss Transform]] · [link](https://arxiv.org/abs/2611.35730) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_PAC_Learning_to_Sample_On_Comp|PAC Learning to Sample: On Computational Aspects of Language Generation]] · [link](https://arxiv.org/abs/2611.33464) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Provably_Near-Optimal_PQ_in_th|Provably Near-Optimal PQ in the Extended Zador Model]] · [link](https://arxiv.org/abs/2611.31579) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Hierarchy_of_Risk_Certificat|A Hierarchy of Risk Certificates for Representation-Based Prediction]] · [link](https://arxiv.org/abs/2611.33333) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_LLM_Complexity_Towards_a_Compu|LLM Complexity: Towards a Computational Complexity View of Large Language Model Inference]] · [link](https://arxiv.org/abs/2611.24943) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_DL101_The_Representation_Capab|DL101 The Representation Capability of Neural Network Models]] · [link](https://arxiv.org/abs/2611.24980) · 📅 Fri, 20 Nov 2026 00:00:00 -0500