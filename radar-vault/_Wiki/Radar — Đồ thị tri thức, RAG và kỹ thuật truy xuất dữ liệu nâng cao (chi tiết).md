---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao]] · 6 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Tổng hợp các nghiên cứu nâng cấp khả năng truy xuất, lập luận trên đồ thị và biểu diễn tri thức:

- **Tổng quan tài liệu sống (LiveSurvey):** Khác với phương pháp tóm tắt đa tài liệu truyền thống, LiveSurvey lưu trữ tài liệu dưới dạng các nút (bài báo, khẳng định) và cạnh (mối quan hệ). Khi có bài báo mới xuất hiện, hệ thống chỉ cập nhật nút tương ứng và viết lại đoạn văn bị ảnh hưởng, tiết kiệm 96% token tính toán và 75% thời gian xử lý.
- **CWAGraph trong Graph-RAG:** Các Graph-RAG thông thường tuân theo Giả định thế giới mở (OWA), dẫn đến thất bại khi xử lý các quy định hoặc tài liệu kỹ thuật chứa phát biểu quy định phạm vi (LCS - "tất cả X, ngoại trừ Y"). CWAGraph thêm lớp CWA giúp biểu diễn chính xác ranh giới quy tắc, đạt hiệu năng vượt trội trên tập benchmark SetQA (493 câu hỏi).
- **Hỏi đáp đa bước GraphWrite-RL:** Agent sử dụng học tăng cường để tự ghi dựng đồ thị tri thức tạm thời trong quá trình đọc văn bản. Để tránh việc agent tự "gian lận" dựa trên đồ thị mình tạo ra, cơ chế Evidence Ledger bắt buộc câu trả lời phải dẫn chứng từ văn bản gốc thu thập trước đó, giúp tăng đáng kể tỷ lệ câu trả lời được chứng minh đầy đủ.
- **Tính trung thực chuỗi hóa (Serialization Faithfulness):** Nghiên cứu chỉ ra rằng việc chuyển đổi đồ thị thành chuỗi văn bản (serialization) nhập vào LLM làm mất tính trung thực cấu trúc. Ngay cả mô hình mạnh như DeepSeek-V4-Flash (đạt 98.9% độ chính xác bài toán đồ thị) cũng bị rơi rớt mất 26.8% kết quả đúng khi đổi tên các nhãn đỉnh/cạnh, cho thấy mô hình phụ thuộc vào ngữ nghĩa tên gọi hơn là cấu trúc đồ thị thực sự.
- Các ứng dụng [[Radar — Xử lý Ngôn ngữ Tự nhiên và Biểu diễn Tri thức|xử lý ngôn ngữ tự nhiên]] khác gồm phân tích cấu trúc cú pháp Text2SPARQL 2026 dùng LangGraph và mô hình BERT đa tác vụ phân loại quan hệ nguyên nhân-kết quả trên PDTB-3.0.

---

## Nguồn (6)
- [[2026-12-19_radar_Toward_Living_Surveys_A_Typed_|Toward Living Surveys: A Typed Relation Graph for Generating and Updating Literature Reviews]] · [link](https://arxiv.org/abs/2612.27329) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_CWAGraph_Retrieving_What_Was_N|CWAGraph: Retrieving What Was Never Explicitly Identified in Graph-Based RAG]] · [link](https://arxiv.org/abs/2612.27273) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Refining_ARUQULA_vs_Rebuilding|Refining ARUQULA vs. Rebuilding It from Scratch at Text2SPARQL 2026: When Less Is Not (Yet) More]] · [link](https://arxiv.org/abs/2612.26198) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_GraphWrite-RL_Writable_Graph_C|GraphWrite-RL: Writable Graph Control with Source-Admissible Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.23703) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Joint_Argument_Identification_|Joint Argument Identification and Causal Relation Classification for Discourse Causality Extraction]] · [link](https://arxiv.org/abs/2612.27722) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Graph_Evidence_Is_Not_Text_Evi|Graph Evidence Is Not Text Evidence: Serialization Faithfulness as Structural Invariance in Graph-Grounded Language Models]] · [link](https://arxiv.org/abs/2612.28303) · 📅 Fri, 18 Dec 2026 00:00:00 -0500