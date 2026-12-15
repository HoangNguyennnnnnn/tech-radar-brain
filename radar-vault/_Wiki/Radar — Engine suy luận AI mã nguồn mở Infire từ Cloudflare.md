---
aliases:
- Cloudflare
- Infire
- Rust
- AI Inference Engine
- SGLang
- RDMA
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: 2026-12-13
---

# Engine suy luận AI mã nguồn mở Infire từ Cloudflare

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-13

## Điểm chính

- Cloudflare mở mã nguồn engine suy luận Infire viết bằng Rust theo giấy phép Apache 2.0.
- Tốc độ prefill nhanh hơn 44% và decode nhanh hơn 14% so với SGLang 0.5.18 trên mô hình Kimi K2.7 Code.
- Hỗ trợ kiến trúc phân tách prefill/decode kết hợp giao thức RDMA để truyền bộ nhớ GPU giữa các máy chủ.
- Tích hợp Rust bindings cho API Python, hỗ trợ tạo văn bản đồng bộ và phát luồng ([[Radar — VLM cho video và suy luận không gian|streaming]]).
- Được phát hành làm tài liệu tham khảo kỹ thuật để tối ưu hóa hiệu suất hệ thống [[Radar — Tối Ưu Hóa Tốc Độ và Hạ Tầng Suy Luận Mô Hình AI (Inference)|suy luận AI]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Engine suy luận AI mã nguồn mở Infire từ Cloudflare (chi tiết)|Engine suy luận AI mã nguồn mở Infire từ Cloudflare — chi tiết]]

## Nguồn (1)
- [[2026-12-13_radar_Cloudflare_open-sources_Infire|Cloudflare open-sources Infire inference engine in Rust]] · [link](https://digestai.news/story/cloudflare-open-sources-infire-inference-engine-in-rust?utm_source=rss) · 📅 Fri, 11 Dec 2026 14:00:00 GMT