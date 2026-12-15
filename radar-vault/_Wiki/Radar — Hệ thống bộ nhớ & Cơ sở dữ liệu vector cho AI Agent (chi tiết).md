---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-08-28'
---

# Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent]] · 3 nguồn · 🗓 2026-08-27

## Tổng hợp đầy đủ

- **Cơ chế lưu trữ và truy xuất không mất mát**:
  - **[[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent|MemPalace]]** không tóm tắt hay diễn dịch lại thông tin mà lưu trữ nguyên bản lịch sử trò chuyện. Cấu trúc chỉ mục của MemPalace được chia thành các phân vùng logic: con người/dự án thành "wings" (cánh), chủ đề thành "rooms" (phòng), và nội dung gốc nằm trong "drawers" (ngăn kéo). Hệ thống sử dụng ChromaDB làm backend mặc định và hoạt động hoàn toàn ngoại tuyến (local-first).
- **Bộ nhớ tự học và đồ thị quan hệ**:
  - **RuVector** kết hợp giữa embedding ngữ nghĩa cục bộ, truy xuất vector bền vững, mối quan hệ đồ thị (graph relationships) và kiểm soát vòng đời bộ nhớ. RuVector học hỏi từ kết quả ghi nhận và phản hồi thực tế (feedback learning) thay vì chỉ đọc dữ liệu đơn thuần. Người dùng có thể lưu trữ và truy xuất nhanh chóng thông qua các lệnh CLI đơn giản mà không cần máy chủ cơ sở dữ liệu.
- **Tìm kiếm cá nhân hóa tích hợp AI**:
  - **Hister** là công cụ tìm kiếm [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] chạy cục bộ. Nó lập chỉ mục toàn văn (full-text) các trang web người dùng đã truy cập (qua tiện ích mở rộng Firefox/Chrome) và các tệp tin cá nhân. Hister hỗ trợ tìm kiếm ngữ nghĩa (semantic search) tùy chọn và có thể kết nối trực tiếp với các trợ lý AI thông qua giao thức Model Context Protocol (MCP).

---

## Nguồn (3)
- [[2026-08-27_radar_MemPalacemempalace|MemPalace/mempalace]] · [link](https://github.com/MemPalace/mempalace)
- [[2026-08-27_radar_asciimoohister|asciimoo/hister]] · [link](https://github.com/asciimoo/hister)
- [[2026-08-25_radar_ruvnetRuVector|ruvnet/RuVector]] · [link](https://github.com/ruvnet/RuVector)

## Liên quan
- [[Radar — Bộ nhớ dài hạn và Quản lý ngữ cảnh cho AI Agent]]