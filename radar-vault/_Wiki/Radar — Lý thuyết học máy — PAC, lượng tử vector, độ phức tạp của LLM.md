---
aliases:
- PAC learning
- product quantization
- Johnson–Lindenstrauss
- độ phức tạp tính toán
- định danh LLaMA
- top-p
- ràng buộc đầu ra
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Sinh ngôn ngữ: PAC học cách lấy mẫu trong mô hình 'generation in the limit' [[2026-11-28_radar_PAC_Learning_to_Sample_On_Comp|nguồn]]; nhìn [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] qua lý thuyết [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền|độ phức tạp]] [[2026-11-21_radar_LLM_Complexity_Towards_a_Compu|nguồn]].
- Nén vector có chứng minh: SVD là phép quay tối ưu cho product quantization [[2026-11-27_radar_Provably_Near-Optimal_PQ_in_th|nguồn]]; ước lượng một-bit qua biến đổi JL nhanh [[2026-12-01_radar_One-Bit_Estimators_via_the_Bal|nguồn]].
- Bảo đảm và chứng chỉ: học tham số mạch xác suất [[2026-12-01_radar_Statistical_Guarantees_for_Pro|nguồn]]; phân cấp chứng chỉ [[Radar — Quản trị và an toàn AI|rủi ro]] cho dự đoán dựa trên biểu diễn [[2026-11-27_radar_A_Hierarchy_of_Risk_Certificat|nguồn]]; tổng quan định lý xấp xỉ phổ quát [[2026-11-21_radar_DL101_The_Representation_Capab|nguồn]].
- Bộ giải mã kiểu LLaMA được xác định bởi hàm nó tính, sai khác một nhóm đối xứng [[2026-12-03_radar_Identifiability_of_LLaMA-style|nguồn]]; giữ nhiều đáp án trong top-p phân cấp có thể giảm độ chính xác một lần rút [[2026-12-03_radar_Keeping_More_Answers_Can_Lower|nguồn]].
- Khi nào lớp ràng buộc đầu ra giữ được năng lực biểu diễn [[2026-12-03_radar_When_Does_Constraint_Enforceme|nguồn]]; giả thuyết mạng nơ-ron tới hạn là thành phần của trí tuệ [[2026-12-03_radar_A_possible_path_towards_intell|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM (chi tiết)|Lý thuyết học máy — PAC, lượng tử vector, độ phức tạp của LLM — chi tiết]]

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