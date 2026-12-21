---
aliases:
- SW-F1
- SPAL-EU
- Problem2Graph
- Distributional Value Profiling
- Temporal Accuracy Drift
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-19'
---

# Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-18

## Vấn đề

- Chỉ số F1 truyền thống bị bóp méo điểm số do các tập dữ liệu thử nghiệm chứa nhiều mẫu gần như trùng lặp (near-duplicates) hoặc trùng với dữ liệu huấn luyện. · 🗓 2026-12-18
- Đánh giá [[An toàn AI]] thường bị lệch do đo lường đơn lẻ: các mô hình có tỷ lệ từ chối nhầm (over-refusal) thấp nhất lại là những mô hình dễ tuân thủ nhất với các yêu cầu độc hại (under-refusal). · 🗓 2026-12-18

## Điểm chính

- Metric Similarity Weighted F1 (SW-F1) gán trọng số giảm dần cho các mẫu trùng lặp, loại bỏ 53-78% điểm số thổi phồng do lặp dữ liệu trên các tập test.
- SPAL-EU cung cấp 7.901 cặp tối thiểu (minimal pairs) trên 12 ngôn ngữ Châu Âu để đánh giá song song hai mặt: từ chối nhầm (OR) và từ chối thiếu (UR).
- Problem2Graph đóng góp 324 kịch bản bài toán thực tế được ghép cặp với công thức đồ thị chuẩn.
- Distributional Value Profiling biểu diễn giá trị con người dưới dạng phân phối đa dạng thay vì một điểm số đơn lẻ để phục vụ căn chỉnh pluralistic [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá|alignment]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ (chi tiết)|Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ — chi tiết]]

## Nguồn (5)
- [[2026-12-18_radar_Problem2Graph_A_Dataset_Pairin|Problem2Graph: A Dataset Pairing Problem Descriptions Grounded in Real-World Scenarios with Graph Formulations]] · [link](https://arxiv.org/abs/2612.26508) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Values_Are_Not_Single_Labels_D|Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts]] · [link](https://arxiv.org/abs/2612.26341) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Temporal_Accuracy_Changes_and_|Temporal Accuracy Changes and Prompt Sensitivity in Zero-Shot LLM Classifiers]] · [link](https://arxiv.org/abs/2612.25438) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Similarity_Weighted_F1_How_Sim|Similarity Weighted F1: How Similarity between Objects Affects Model Evaluation]] · [link](https://arxiv.org/abs/2612.26974) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SPAL-EU_Measuring_Multilingual|SPAL-EU: Measuring Multilingual Alignment with Minimal Pairs in Twelve European Languages]] · [link](https://arxiv.org/abs/2612.27083) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Quản trị và Đánh giá AI (AI Governance & Evaluation)]]