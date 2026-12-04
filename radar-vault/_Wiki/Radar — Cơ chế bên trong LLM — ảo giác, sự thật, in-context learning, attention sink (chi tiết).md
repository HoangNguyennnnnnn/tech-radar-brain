---
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink]] · 12 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

10 bài arXiv về cơ chế bên trong mô hình ngôn ngữ.

- Sáng tạo và ảo giác dùng chung cơ chế trong LLM — chứng minh bằng diễn giải cơ chế và can thiệp nội bộ có mục tiêu, không chỉ tương quan. [[2026-12-01_radar_Creativity_and_Hallucinations_|nguồn]]
- Vector khái niệm chỉ phản ánh phần đối xứng của cấu trúc khái niệm toán học (nghiên cứu macro-interpretability). [[2026-12-01_radar_Concept_vectors_reflect_only_t|nguồn]]
- Giả thuyết biểu diễn Platonic trong không gian Jacobian: mô hình ngôn ngữ và thị giác thống nhất với nhau xấp xỉ tới một phép quay. [[2026-11-27_radar_The_Platonic_Representation_Hy|nguồn]]
- 'Cột sống chức năng' của mạng sâu: tìm ở mỗi lớp không gian con biểu diễn thật sự chi phối hành vi với tác vụ. [[2026-11-27_radar_Compressible_Representations_F|nguồn]]
- Các trục 'bán chính tắc' trong biểu diễn LLM: trục toạ độ riêng lẻ có mang nghĩa hay nghĩa chỉ nằm ở hướng. [[2026-11-24_radar_Partially_canonical_axes_in_la|nguồn]]
- Mô hình ngôn ngữ nén và so sánh thế nào: 'bản đồ hiệp phương sai token' cho các tác vụ chọn giữa phương án có cấu trúc. [[2026-11-24_radar_How_Language_Models_Compress_a|nguồn]]
- Mô hình hoá động lực suy luận của LLM bằng biểu diễn cấu trúc (hoạt động kéo dài xen thao tác cục bộ) để dự đoán tiếp nối và chi phí tính toán. [[2026-11-21_radar_Modeling_LLM_Reasoning_Dynamic|nguồn]]
- Truy hồi sự thật theo hình học trong [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|transformer]] — cách hiểu 'ma trận trọng số là bộ nhớ liên kết' đòi số tham số tăng tuyến tính theo số sự thật. [[2026-11-21_radar_Geometric_Factual_Recall_in_Tr|nguồn]]
- Nắm động lực in-context learning bằng 'toán tử tác vụ' — giải thích cơ chế ICL và tránh phải xử lý lại toàn bộ ví dụ mỗi lần suy luận. [[2026-11-21_radar_Capturing_In-Context_Learning_|nguồn]]
- 'BOS Summary': token đầu tiên quan trọng — hiện tượng [[Radar — Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink|attention sink]] dồn attention vào token BOS dưới mặt nạ nhân quả. [[2026-11-21_radar_BOS_Summary_The_First_Token_Ma|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về ảo giác và cách mô hình cập nhật niềm tin.

- UnCommit: gỡ thói 'cam kết quá mức' để giảm ảo giác, khi mô hình hay trả lời trôi chảy nhưng sai thay vì thừa nhận không chắc [[2026-12-03_radar_UnCommit_Unlearning_Overcommit|nguồn]]
- Ở hai mô hình 8B, lan truyền thay đổi bằng chứng và đọc ra kết luận bị tách rời khi sửa niềm tin có chọn lọc: một token có thể lật phán quyết; công cụ EIC theo dõi bằng chứng ủng hộ/phản đối từng nhận định [[2026-12-03_radar_One_Token_Flips_the_Verdict_Hy|nguồn]]

## Nguồn (12)
- [[2026-12-03_radar_UnCommit_Unlearning_Overcommit|UnCommit: Unlearning Overcommitment to Reduce Hallucinations in Large Language Models]] · [link](https://arxiv.org/abs/2612.03002) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_One_Token_Flips_the_Verdict_Hy|One Token Flips the Verdict: Hypergraph Propagation and State Readout Dissociate in Selective Belief Revision]] · [link](https://arxiv.org/abs/2612.03544) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Creativity_and_Hallucinations_|Creativity and Hallucinations Share Mechanisms in LLMs]] · [link](https://arxiv.org/abs/2611.35273) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Concept_vectors_reflect_only_t|Concept vectors reflect only the symmetric part of the conceptual structure of mathematics]] · [link](https://arxiv.org/abs/2611.35747) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Platonic_Representation_Hy|The Platonic Representation Hypothesis in Jacobian-Space: Language and Vision Models Agree Approximately Up to a Rotation]] · [link](https://arxiv.org/abs/2611.33304) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Compressible_Representations_F|Compressible Representations: Functional Spines in Deep Neural Networks]] · [link](https://arxiv.org/abs/2611.31817) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Partially_canonical_axes_in_la|Partially canonical axes in large language model representations]] · [link](https://arxiv.org/abs/2611.26920) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_How_Language_Models_Compress_a|How Language Models Compress and Compare: Understanding Selection with Token Covariance Maps]] · [link](https://arxiv.org/abs/2611.26874) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Modeling_LLM_Reasoning_Dynamic|Modeling LLM Reasoning Dynamics with Structural Representations]] · [link](https://arxiv.org/abs/2611.23749) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Geometric_Factual_Recall_in_Tr|Geometric Factual Recall in Transformers]] · [link](https://arxiv.org/abs/2605.12426) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Capturing_In-Context_Learning_|Capturing In-Context Learning Dynamics with Task Operators]] · [link](https://arxiv.org/abs/2610.01054) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_BOS_Summary_The_First_Token_Ma|BOS Summary: The First Token Matters]] · [link](https://arxiv.org/abs/2611.23508) · 📅 Fri, 20 Nov 2026 00:00:00 -0500