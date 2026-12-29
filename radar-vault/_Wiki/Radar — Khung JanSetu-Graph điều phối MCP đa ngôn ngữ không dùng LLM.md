---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- JanSetu-Graph
- Samyama-Graph
- Model Context Protocol
- MCP
- Zero-LLM
- Property Graph
- Rust
updated: '2026-12-29'
status: draft
source_count: 1
---

# Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- JanSetu-Graph (trên nền Samyama-Graph) là khung đồ thị thuộc tính viết bằng Rust, giúp điều phối công cụ MCP qua 22 ngôn ngữ chính thức của Ấn Độ mà không cần dùng LLM tạo token.
- Giải quyết 3 thất bại lớn của hệ thống cũ: trôi lệch biểu mẫu ở mô hình nhỏ, đảo ngược chuỗi pháp lý ở chỉ mục vector phẳng, và ngưỡng cosine không đồng nhất giữa các bộ chữ viết.
- Sử dụng mô hình kiểm soát quyết định Cypher-AST để đóng các khoảng hở công cụ trùng lặp mà không cần giải mã token.
- Đạt độ chính xác điều phối từ 96.43% đến 100% trên 24 ngôn ngữ, 589 bản án Tối cao Pháp viện và 821 truy vấn cơ sở dữ liệu thực tế.
- Xử lý hệ thống đồ thị quy mô 2.85 triệu nút và 5.80 triệu cạnh với độ trễ thấp.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM (chi tiết)|Khung JanSetu-Graph điều phối MCP đa ngôn ngữ không dùng LLM — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_Zero-LLM_Cross-Lingual_Graph-C|Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy]] · [link](https://arxiv.org/abs/2612.29724) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tiêu chuẩn Giao tiếp Protocol và Nền tảng So sánh Mô hình]]