---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-27
status: draft
source_count: 5
---

# Tiến bộ trong RAG và truy xuất tài liệu thị giác (Visual Document Retrieval) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiến bộ trong RAG và truy xuất tài liệu thị giác (Visual Document Retrieval)]] · 5 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Kiến trúc RAG đang dịch chuyển mạnh mẽ hướng tới truy xuất trực quan và tối ưu hóa cấu trúc. Giải pháp Dual-Index GraphRAG chứng minh có thể đạt được hiệu quả của GraphRAG trên Search Engine thông thường mà không cần cài đặt thêm Graph Database: lưu trữ các bộ ba (Subject, Relation, Object) thành chỉ mục riêng giúp tăng độ chính xác trả lời thêm 4.6 điểm phần trăm trên corpus doanh nghiệp. Khung GRAM củng cố hướng đi này bằng cách đưa ngữ cảnh hàng xóm và quan hệ vào điểm số truy xuất đa phương thức.

Ở mảng tối ưu chi phí và xử lý tài liệu phức tạp, CARROT giải quyết vấn đề ích lợi không đơn điệu (non-monotonic utility) của việc tăng số lượng chunk bằng MCTS. Khung DFAR huấn luyện agent trả lời câu hỏi tài liệu thị giác qua các hành động cắt vùng ảnh và lật trang dựa trên học tăng cường tự thân. Cuối cùng, tổng quan về Visual Document Retrieval (VDR) hệ thống hóa các kiến trúc từ ColPali (multi-vector late interaction) tới DSE (dense single-vector), cho thấy xu hướng thay thế luồng OCR truyền thống bằng các mô hình nhúng ảnh trực tiếp để tránh mất mát thông tin bảng biểu và bố cục.

---

## Nguồn (5)
- [[2026-12-27_radar_GraphRAG_Without_a_Graph_Datab|GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine]] · [link](https://arxiv.org/abs/2612.40121) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
- [[2026-12-27_radar_GRAM_Graph-Aware_Relation-Cond|GRAM: Graph-Aware Relation-Conditioned Multimodal Retrieval for Knowledge Graph-Augmented Generation]] · [link](https://arxiv.org/abs/2612.39857) · 📅 Sat, 26 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_CARROT_A_Learned_Cost-Constrai|CARROT: A Learned Cost-Constrained Retrieval Optimization System for RAG]] · [link](https://arxiv.org/abs/2411.00744) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_DFAR_Demonstration-Free_Agenti|DFAR: Demonstration-Free Agentic Reinforcement Learning with Curriculum Reward for Visually-Rich Document Question Answering]] · [link](https://arxiv.org/abs/2612.31885) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Advances_in_Visual_Document_Re|Advances in Visual Document Retrieval: Architectures, Benchmarks, and Challenges]] · [link](https://arxiv.org/abs/2612.31527) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
