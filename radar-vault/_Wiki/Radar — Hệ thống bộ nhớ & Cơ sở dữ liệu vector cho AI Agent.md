---
type: note
aliases:
- MemPalace
- Hister
- RuVector
- AI Memory
- Vector DB
- Semantic Search
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-06'
---

# Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent

> 🔬 Nghiên cứu · 3 nguồn · 🗓 🆕 Mới 2026-08-27

## Điểm chính

- Các giải pháp bộ nhớ cục bộ ([[Radar — Ứng dụng ưu tiên lưu trữ cục bộ & Bảo mật (Local-first)|local-first]]) và [[Radar — Rủi rủi vận hành, bảo mật dữ liệu và gánh nặng chi phí của các mô hình AI lớn|bảo mật dữ liệu]] đang trở thành ưu tiên hàng đầu để [[AI Agent]] lưu trữ thông tin qua các phiên làm việc.
- **MemPalace** lưu trữ lịch sử hội thoại dưới dạng văn bản gốc (verbatim), đạt tỷ lệ thu hồi 96.6% R@5 trên LongMemEval mà không cần gọi API ngoài.
- **RuVector** là chất nền bộ nhớ (memory substrate) dạng Vector GNN hiệu năng cao viết bằng Rust, hỗ trợ tự học từ phản hồi thực tế.
- **Hister** hoạt động như một công cụ tìm kiếm cá nhân riêng tư, lập chỉ mục toàn bộ nội dung trang web đã truy cập và file cục bộ, hỗ trợ kết nối qua MCP.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent (chi tiết)|Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent — chi tiết]]

## Nguồn (3)
- [[2026-08-27_radar_MemPalacemempalace|MemPalace/mempalace]] · [link](https://github.com/MemPalace/mempalace)
- [[2026-08-27_radar_asciimoohister|asciimoo/hister]] · [link](https://github.com/asciimoo/hister)
- [[2026-08-25_radar_ruvnetRuVector|ruvnet/RuVector]] · [link](https://github.com/ruvnet/RuVector)

## Liên quan
- [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện]]
- [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI]]
- [[Radar — Bộ nhớ bền vững cho AI]]
- [[Radar — Bộ nhớ dài hạn và Quản lý ngữ cảnh cho AI Agent]]
- [[Radar — Khung phát triển & Quản lý bộ nhớ cho AI Agent (Agent Frameworks & Memory) (chi tiết)]]
- [[Radar — Giải pháp bộ nhớ dài hạn & Lớp ngữ cảnh cho AI Agent]]
- [[Radar — Giải pháp bộ nhớ dài hạn & Lớp ngữ cảnh cho AI Agent (chi tiết)]]