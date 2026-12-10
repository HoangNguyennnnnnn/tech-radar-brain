---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-10
---

# Hạ tầng Bộ nhớ và Quản lý Vòng đời Dữ liệu cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Bộ nhớ và Quản lý Vòng đời Dữ liệu cho AI Agent]] · 2 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Khắc phục điểm yếu lưu trữ ngắn hạn của RAG và Đồ thị tri thức (Knowledge Graph), công nghệ bộ nhớ dành cho [[AI Agent]] đang có bước tiến lớn. Dự án mã nguồn mở Hindsight (đổi tên từ Vectorize) giới thiệu kiến trúc bộ nhớ giúp agent không chỉ ghi nhớ lịch sử hội thoại mà còn học hỏi và điều chỉnh mô hình quyết định qua thời gian. Hindsight vượt qua các giải pháp hiện có trên benchmark LongMemEval về nhiệm vụ bộ nhớ dài hạn.

Song song đó, nghiên cứu [[Radar — Hạ tầng Bộ nhớ và Quản lý Vòng đời Dữ liệu cho AI Agent|post-graph-rag]] mang đến giải pháp quản lý vòng đời [[Radar — Bộ nhớ dài hạn và quản lý ngữ cảnh cho agent LLM|bộ nhớ Agent]] tích hợp sâu trong PostgreSQL 18. Bằng cách sử dụng tín hiệu suy giảm theo thời gian liên tục (Continuous-Time Decaying Signals), lớp phủ khái niệm 3 tầng (Concept Overlays) và cơ chế chỉ cập nhật (UPDATE-only tombstoning), post-graph-rag đạt độ chính xác 97,44% trên 78 bài kiểm tra kiến thức LongMemEval. Giải pháp này loại bỏ hiện tượng ghi đè phá hủy dữ liệu lịch sử (vốn làm giảm độ chính xác truy vấn từ 100% xuống 28,6% ở các hệ thống RAG truyền thống) và bảo vệ dữ liệu khi nguồn tin bị rút lại hoặc hết hạn.

---

## Nguồn (2)
- [[2026-12-10_radar_hindsightaihindsight|hindsightai/hindsight]] · [link](https://github.com/hindsightai/hindsight)
- [[2026-12-10_radar_Living_Governed_Agent_Memory_i|Living, Governed Agent Memory in PostgreSQL (post-graph-rag) - Continuous-Time Decaying Signals, Concept Overlays, and Self-Auditing Ontologies]] · [link](https://arxiv.org/abs/2612.14093) · 📅 Thu, 10 Dec 2026 00:00:00 -0500