---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- LiveSurvey
- CWAGraph
- ARUQULA
- GraphWrite-RL
- Text2SPARQL
- Serialization Faithfulness
updated: '2026-12-20'
status: draft
source_count: 6
---

# Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- LiveSurvey biểu diễn tri thức dưới dạng đồ thị quan hệ có kiểu (typed relation graph), giúp cập nhật bài khảo sát khoa học động mà chỉ tốn 4% số token so với tạo lại từ đầu.
- CWAGraph bổ sung lớp Giả định thế giới đóng (CWA) cho Graph-RAG để xử lý chính xác các phát biểu toàn vẹn cục bộ (LCS).
- Thử nghiệm hai kiến trúc LLM Agent (dựa trên LangGraph và tool calls) cho thách thức Text2SPARQL 2026 trên RDF Knowledge Graph.
- GraphWrite-RL huấn luyện agent xây dựng đồ thị tạm thời khi đọc văn bản, đạt F1 54.13 trên các tập QA đa bước.
- Mô hình phân loại quan hệ nguyên nhân - kết quả đa tác vụ dựa trên BERT đạt kết quả vượt trội trên quân thể PDTB-3.0.
- Đánh giá chỉ ra các LLM dựa trên đồ thị bị thiếu tính bất biến cấu trúc (structural invariance): thay đổi tên nhãn về mặt ngữ nghĩa làm giảm độ chính xác trùng khớp đẳng cấu từ 96.9% xuống 70.1%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao (chi tiết)|Đồ thị tri thức, RAG và kỹ thuật truy xuất dữ liệu nâng cao — chi tiết]]

## Nguồn (6)
- [[2026-12-19_radar_Toward_Living_Surveys_A_Typed_|Toward Living Surveys: A Typed Relation Graph for Generating and Updating Literature Reviews]] · [link](https://arxiv.org/abs/2612.27329) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_CWAGraph_Retrieving_What_Was_N|CWAGraph: Retrieving What Was Never Explicitly Identified in Graph-Based RAG]] · [link](https://arxiv.org/abs/2612.27273) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Refining_ARUQULA_vs_Rebuilding|Refining ARUQULA vs. Rebuilding It from Scratch at Text2SPARQL 2026: When Less Is Not (Yet) More]] · [link](https://arxiv.org/abs/2612.26198) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_GraphWrite-RL_Writable_Graph_C|GraphWrite-RL: Writable Graph Control with Source-Admissible Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.23703) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Joint_Argument_Identification_|Joint Argument Identification and Causal Relation Classification for Discourse Causality Extraction]] · [link](https://arxiv.org/abs/2612.27722) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Graph_Evidence_Is_Not_Text_Evi|Graph Evidence Is Not Text Evidence: Serialization Faithfulness as Structural Invariance in Graph-Grounded Language Models]] · [link](https://arxiv.org/abs/2612.28303) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker]]
- [[Radar — -Hạ tầng dữ liệu & RAG cho AI-]]
- [[Radar — RAG thế hệ mới và quản lý tri thức bằng đồ thị]]