---
type: note
aliases:
- diễn giải cơ chế
- ảo giác
- in-context learning
- attention sink
- biểu diễn Platonic
- UnCommit
- sửa niềm tin
source_count: 12
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-15'
---

# Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink

> 🔬 Nghiên cứu · 12 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Sáng tạo và ảo giác dùng chung cơ chế — chứng minh bằng can thiệp nội bộ, không chỉ tương quan [[2026-12-01_radar_Creativity_and_Hallucinations_|nguồn]].
- Cách mô hình lưu và dùng tri thức: truy hồi sự thật theo hình học thay cho 'bộ nhớ liên kết' [[2026-11-21_radar_Geometric_Factual_Recall_in_Tr|nguồn]]; toán tử tác vụ giải thích [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|in-context learning]] [[2026-11-21_radar_Capturing_In-Context_Learning_|nguồn]]; bản đồ hiệp phương sai token cho tác vụ lựa chọn [[2026-11-24_radar_How_Language_Models_Compress_a|nguồn]].
- Cấu trúc biểu diễn: ngôn ngữ và thị giác thống nhất tới một phép quay trong không gian Jacobian [[2026-11-27_radar_The_Platonic_Representation_Hy|nguồn]]; trục toạ độ 'bán chính tắc' [[2026-11-24_radar_Partially_canonical_axes_in_la|nguồn]]; 'cột sống chức năng' mỗi lớp [[2026-11-27_radar_Compressible_Representations_F|nguồn]]; vector khái niệm chỉ phản ánh phần đối xứng [[2026-12-01_radar_Concept_vectors_reflect_only_t|nguồn]].
- Attention sink ở token BOS [[2026-11-21_radar_BOS_Summary_The_First_Token_Ma|nguồn]]; động lực suy luận dạng cấu trúc [[2026-11-21_radar_Modeling_LLM_Reasoning_Dynamic|nguồn]].
- Gỡ thói 'cam kết quá mức' để giảm ảo giác (UnCommit) [[2026-12-03_radar_UnCommit_Unlearning_Overcommit|nguồn]]; ở mô hình 8B, lan truyền bằng chứng và đọc ra kết luận bị tách rời khi sửa niềm tin, một token có thể lật phán quyết [[2026-12-03_radar_One_Token_Flips_the_Verdict_Hy|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink (chi tiết)|Cơ chế bên trong LLM — ảo giác, sự thật, in-context learning, attention sink — chi tiết]]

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

## Liên quan
- [[Radar — Khả năng nhận biết và điều kiện hóa vector can thiệp (Injected Concepts)]]