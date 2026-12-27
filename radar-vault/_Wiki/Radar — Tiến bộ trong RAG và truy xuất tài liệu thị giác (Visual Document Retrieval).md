---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-summary
aliases:
- GraphRAG
- Dual-Index
- GRAM
- CARROT
- DFAR
- Visual Document Retrieval
- ColPali
updated: '2026-12-27'
status: draft
source_count: 5
---

# Tiến bộ trong RAG và truy xuất tài liệu thị giác (Visual Document Retrieval)

> 📈 Xu hướng · 5 nguồn · 🗓 🆕 Mới 2026-12-27

## Điểm chính

- Triển khai GraphRAG không cần cơ sở dữ liệu đồ thị bằng cách lưu bộ ba (Triplet) vào chỉ mục thứ hai trên công cụ tìm kiếm văn bản chuẩn, giúp tăng recall@10 thêm +9.1 điểm phần trăm.
- Kỹ thuật GRAM bổ sung tín hiệu đồ thị vào CLIP encoder mà không cần huấn luyện lại, giúp tăng NDCG@5 lên tới 9.3%.
- CARROT sử dụng tìm kiếm cây Monte Carlo (MCTS) để tìm kết hợp chunk nội dung tối ưu cho RAG dưới ràng buộc chi phí.
- DFAR áp dụng học tăng cường với phần thưởng giáo trình (curriculum reward) hỗ trợ trả lời câu hỏi tài liệu đa thị giác mà không cần trajectory mẫu từ chuyên gia.
- Xu hướng Visual Document Retrieval (VDR) loại bỏ hoàn toàn giai đoạn OCR, nhúng trực tiếp ảnh trang tài liệu thông qua mô hình Vision-Language (ColPali, DSE).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tiến bộ trong RAG và truy xuất tài liệu thị giác (Visual Document Retrieval) (chi tiết)|Tiến bộ trong RAG và truy xuất tài liệu thị giác (Visual Document Retrieval) — chi tiết]]

## Nguồn (5)
- [[2026-12-27_radar_GraphRAG_Without_a_Graph_Datab|GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine]] · [link](https://arxiv.org/abs/2612.40121) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
- [[2026-12-27_radar_GRAM_Graph-Aware_Relation-Cond|GRAM: Graph-Aware Relation-Conditioned Multimodal Retrieval for Knowledge Graph-Augmented Generation]] · [link](https://arxiv.org/abs/2612.39857) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_CARROT_A_Learned_Cost-Constrai|CARROT: A Learned Cost-Constrained Retrieval Optimization System for RAG]] · [link](https://arxiv.org/abs/2411.00744) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_DFAR_Demonstration-Free_Agenti|DFAR: Demonstration-Free Agentic Reinforcement Learning with Curriculum Reward for Visually-Rich Document Question Answering]] · [link](https://arxiv.org/abs/2612.31885) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Advances_in_Visual_Document_Re|Advances in Visual Document Retrieval: Architectures, Benchmarks, and Challenges]] · [link](https://arxiv.org/abs/2612.31527) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung GMM-RAG truy xuất đa phương thức kết hợp Đồ thị tri thức]]