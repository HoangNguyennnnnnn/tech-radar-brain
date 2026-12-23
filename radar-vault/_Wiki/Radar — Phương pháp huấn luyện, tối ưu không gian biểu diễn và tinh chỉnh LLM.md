---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- LD-SFT
- Subspace Protection
- PEFT
- Pre-Training Data Order
- Platonic Representation Hypothesis
- Signed Scale Metric
updated: '2026-12-23'
status: draft
source_count: 6
---

# Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-23

## Điểm chính

- Low-Divergence SFT (LD-SFT) nâng cao hiệu quả chưng cất tự thân (OPSD) bằng cách tăng trọng số cho các token có độ phân kỳ giữa học sinh và giáo viên thấp.
- Tổng quan về bảo vệ không gian con (Subspace Protection) trong PEFT chỉ ra chi phí ẩn: mỗi hướng tham số được bảo vệ đều làm giảm tính linh hoạt (plasticity) của mô hình.
- Thứ tự khối dữ liệu tiền huấn luyện (blocked vs shuffled) tác động đến mất mát dữ liệu nhiều hơn việc tái cân bằng domain; việc duyệt lại dữ liệu pha trộn ở cuối giúp hạn chế quên tri thức.
- Biểu diễn ngôn ngữ phụ thuộc vào quy mô: khoảng cách Edit làm chủ ở cấp vi mô, hình học hình cầu (spherical) tối ưu cho từ/câu, và hình học hyperbolic làm chủ ở cấp văn bản lớn.
- Căn chỉnh biểu diễn toán học giữa tiếng Anh và mã Lean formal đạt CKA* 0,636; việc thay thế hằng số bằng tên biến giả làm giảm tới 54,2% độ căn chỉnh.
- Thước đo có dấu (Signed Scale) sử dụng đầu phân cực phát hiện triệt để các câu mâu thuẫn ngữ nghĩa, giảm tỷ lệ chấp nhận câu trái ngược từ 14,10% xuống 1,26%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM (chi tiết)|Phương pháp huấn luyện, tối ưu không gian biểu diễn và tinh chỉnh LLM — chi tiết]]

## Nguồn (6)
- [[2026-12-23_radar_Stronger_Yet_Not_Better_Demyst|Stronger, Yet Not Better: Demystifying Self-Distillation Initialization]] · [link](https://arxiv.org/abs/2612.31820) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_to_Protect_and_How_A_Unif|What to Protect, and How: A Unified View of Subspace Protection in Parameter-Efficient Adaptation of Language Models]] · [link](https://arxiv.org/abs/2612.31557) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_The_Effect_of_Data_Ordering_on|The Effect of Data Ordering on Encoder Pre-Training]] · [link](https://arxiv.org/abs/2612.31812) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_What_Formal_and_Natural-Langua|What Formal and Natural-Language Representations of Mathematics Share: A Lean-Verified Analysis through the Lens of the Platonic Representation Hypothesis]] · [link](https://arxiv.org/abs/2612.31683) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Scale-Dependent_Geometry_of_La|Scale-Dependent Geometry of Language: From String Metrics to Spherical Similarity and Hyperbolic Macro-Structure]] · [link](https://arxiv.org/abs/2612.32580) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Unrelated_Is_Not_Opposed_A_Sig|Unrelated Is Not Opposed: A Signed Scale for Meaning Preservation]] · [link](https://arxiv.org/abs/2612.31726) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hiện tượng Manifold Recrystallization gây suy giảm đột ngột an toàn và suy luận]]
- [[Radar — Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT (chi tiết)]]
- [[Radar — Hiệu chỉnh độ tin cậy mô hình suy luận bằng LD-SFT]]