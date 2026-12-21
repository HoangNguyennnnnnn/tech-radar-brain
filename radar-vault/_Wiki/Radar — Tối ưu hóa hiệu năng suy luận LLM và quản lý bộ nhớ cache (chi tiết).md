---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache]] · 4 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Tối ưu hiệu năng vận hành và [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|suy luận LLM]] trên thực địa:

- **[[Radar — Tối ưu hóa hiệu năng suy luận LLM và quản lý bộ nhớ cache|Closed-Book Thinking]] cho suy luận ngữ cảnh dài:** Với tài liệu dài, việc đọc KV cache ở mỗi token decode gây tốn kém chi phí. Giao thức Closed-book thinking yêu cầu mô hình gọi công cụ ghi lại các dữ liệu cần thiết, sau đó ẩn hoàn toàn tài liệu và bỏ qua KV cache của nó trong các bước suy luận còn lại. Kỹ thuật này giúp giữ nguyên độ chính xác nhưng giảm thời gian giải mã tính toán xuống hơn 5 lần.
- **Cache ngữ nghĩa AstralCache:** Các hệ thống cache ngữ nghĩa hiện tại thường bỏ qua thông tin tương trợ hoặc xung đột giữa các phản hồi gần giống nhau. AstralCache sử dụng Shapley values để tính toán mức độ đóng góp bằng chứng của từng phản hồi trong cache và học từ phản hồi xác minh, đạt tỷ lệ tái sử dụng phản hồi chính xác vượt trội so với các baseline.
- **Điều hướng theo độ khó DA-ITS:** Thay vì áp dụng vector điều hướng (steering vector) cố định, DA-ITS xác định các mẫu dữ liệu khó thông qua chỉ số pointwise v-usable information (PVI) trong ngữ cảnh, từ đó xây dựng vector điều hướng tập trung vào các mẫu khó, giúp tăng điểm Macro-F1 trên các bài toán sinh y tế và lâm sàng.
- **Giảm tranh chấp tài nguyên trên thiết bị (On-Device Contention):** Khi chạy LLM (Qwen2.5-1.5B) song song với ứng dụng nặng (game 3D) trên điện thoại như Samsung Galaxy S25, FPS của game bị sụt giảm từ 90 xuống 28 và dễ bị tràn bộ nhớ (OOM). Khung giải pháp mới tự động điều chỉnh bộ nhớ GPU, nén KV cache dựa trên hàm dự đoán chất lượng (Quality Cost Function - QCF) và từ chối nén khi chất lượng bị đe dọa, giúp duy trì FPS game trên 95.6% và triệt tiêu lỗi sụt OOM.

---

## Nguồn (4)
- [[2026-12-19_radar_Closed-Book_Thinking_Cutting_t|Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes]] · [link](https://arxiv.org/abs/2612.28085) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_AstralCache_Semantic_Caching_v|AstralCache: Semantic Caching via Answer Selection and Trusted Reuse with Adaptive Learning]] · [link](https://arxiv.org/abs/2612.26411) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Difficulty-Aware_Inference-Tim|Difficulty-Aware Inference-Time Steering for Large Language Models]] · [link](https://arxiv.org/abs/2612.27847) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Contention-Aware_On-Device_LLM|Contention-Aware On-Device LLM Inference with Quality-Predicted KV Cache Compression]] · [link](https://arxiv.org/abs/2612.27983) · 📅 Fri, 18 Dec 2026 00:00:00 -0500