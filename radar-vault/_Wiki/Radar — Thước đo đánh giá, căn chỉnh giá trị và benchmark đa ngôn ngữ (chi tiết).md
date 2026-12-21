---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-18
---

# Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Thước đo đánh giá, căn chỉnh giá trị và benchmark đa ngôn ngữ]] · 5 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

[[Radar — Nghiên cứu tối ưu hóa thuật toán, Đánh giá mô hình và Khoa học máy tính|Đánh giá mô hình]] AI đòi hỏi các công cụ chuẩn xác hơn để tránh các bẫy số liệu. Metric Similarity Weighted F1 (SW-F1) xử lý vấn đề padding và dữ liệu lặp lại bằng cách chia nhỏ quyền quyết định của các mẫu tương đồng, phản ánh đúng số lượng trường hợp độc lập hiệu lực. Benchmark SPAL-EU chỉ ra mối quan hệ đánh đổi rõ rệt giữa Over-Refusal và Under-Refusal (hệ số Spearman $\rho=-0,76$ ở ngôn ngữ giàu tài nguyên), đồng thời tiết lộ ở các ngôn ngữ ít tài nguyên, mô hình thường từ chối kém hơn (52,5% so với 62,2%) do câu trả lời thiếu mượt mà. Về biểu diễn tri thức và giá trị, Problem2Graph tạo bộ dữ liệu chuẩn hóa ghép nối văn bản mô tả thực tế với cấu trúc đồ thị; bộ khung Distributional Value Profiling biểu diễn sự biến đổi giá trị văn hóa/chính trị theo dạng phân phối xác suất và sử dụng Optimal Transport để mô hình hóa sự dịch chuyển giá trị theo bối cảnh, giúp tăng độ tương thích với phản hồi khảo sát thực tế. Trong khi đó, nghiên cứu về Temporal Accuracy Drift khuyến cáo cần phân rã biến đổi tỷ lệ lớp (class proportions) khi đánh giá sự sụt giảm độ chính xác của LLM classifier theo thời gian.

---

## Nguồn (5)
- [[2026-12-18_radar_Problem2Graph_A_Dataset_Pairin|Problem2Graph: A Dataset Pairing Problem Descriptions Grounded in Real-World Scenarios with Graph Formulations]] · [link](https://arxiv.org/abs/2612.26508) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Values_Are_Not_Single_Labels_D|Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts]] · [link](https://arxiv.org/abs/2612.26341) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Temporal_Accuracy_Changes_and_|Temporal Accuracy Changes and Prompt Sensitivity in Zero-Shot LLM Classifiers]] · [link](https://arxiv.org/abs/2612.25438) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Similarity_Weighted_F1_How_Sim|Similarity Weighted F1: How Similarity between Objects Affects Model Evaluation]] · [link](https://arxiv.org/abs/2612.26974) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_SPAL-EU_Measuring_Multilingual|SPAL-EU: Measuring Multilingual Alignment with Minimal Pairs in Twelve European Languages]] · [link](https://arxiv.org/abs/2612.27083) · 📅 Thu, 17 Dec 2026 00:00:00 -0500