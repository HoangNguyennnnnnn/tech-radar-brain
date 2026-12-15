---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-13
---

# Engine suy luận AI mã nguồn mở Infire từ Cloudflare — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Engine suy luận AI mã nguồn mở Infire từ Cloudflare]] · 1 nguồn · 🗓 2026-12-13

## Tổng hợp đầy đủ

Cloudflare đã mở mã nguồn dự án [[Radar — Engine suy luận AI mã nguồn mở Infire từ Cloudflare|Infire]] – một engine [[Radar — Tối Ưu Hóa Tốc Độ và Hạ Tầng Suy Luận Mô Hình AI (Inference)|suy luận AI]] phát triển bằng Rust – nhằm cải thiện hiệu suất GPU cho các tác vụ AI khối lượng lớn. Dù hiện tại hỗ trợ ít mô hình hơn so với các engine thế hệ mới khác, [[Radar — Engine suy luận AI mã nguồn mở Infire từ Cloudflare|Infire]] đóng vai trò là mô hình tham chiếu cho cộng đồng về việc xây dựng hệ thống suy luận an toàn bộ nhớ (memory-safe). 

Kiến trúc của Infire phân tách giai đoạn prefill (tốn tài nguyên tính toán) và decode (tốn băng thông bộ nhớ) ra các máy chủ riêng biệt, sử dụng giao thức RDMA để di chuyển dữ liệu GPU. Thử nghiệm trên hệ thống 8x GPU H200 cho thấy Infire đạt hiệu năng vượt trội hơn SGLang 0.5.18 về cả latency lẫn throughput đối với mô hình Kimi K2.7 Code.

## Nguồn (1)
- [[2026-12-13_radar_Cloudflare_open-sources_Infire|Cloudflare open-sources Infire inference engine in Rust]] · [link](https://digestai.news/story/cloudflare-open-sources-infire-inference-engine-in-rust?utm_source=rss) · 📅 Fri, 11 Dec 2026 14:00:00 GMT