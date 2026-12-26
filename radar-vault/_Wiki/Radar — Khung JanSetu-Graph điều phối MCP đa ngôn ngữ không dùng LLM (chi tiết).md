---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-22
---

# Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM]] · 1 nguồn · 🗓 2026-12-22

## Tổng hợp đầy đủ

[[Radar — Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM|JanSetu-Graph]] là giải pháp kỹ thuật hạ tầng định tuyến công cụ MCP (Model Context Protocol) hiệu năng cao cho các ứng dụng pháp lý và y tế đa ngữ. Thay vì phụ thuộc vào các LLM tốn kém và chậm chạp để hiểu truy vấn và gọi API, [[Radar — Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM|JanSetu-Graph]] sử dụng đồ thị thuộc tính nhúng lập trình bằng Rust. Mô hình kết hợp tìm kiếm HNSW hai chiều và xác minh pháp lý ngược, giúp định tuyến chính xác câu hỏi của người dùng bằng 22 ngôn ngữ vào đúng công cụ chuyên môn mà không bị lỗi trôi biểu mẫu hay nhầm lẫn thứ tự hiệu lực của các văn bản luật.

---

## Nguồn (1)
- [[2026-12-22_radar_Zero-LLM_Cross-Lingual_Graph-C|Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy]] · [link](https://arxiv.org/abs/2612.29724) · 📅 Mon, 21 Dec 2026 00:00:00 -0500