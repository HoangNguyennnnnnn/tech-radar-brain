---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-25
---

# Kiến Trúc GraphRAG, Quản Lý Tri Thức & Phân Tích Dữ Liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến Trúc GraphRAG, Quản Lý Tri Thức & Phân Tích Dữ Liệu]] · 4 nguồn · 🗓 2026-10-25

## Tổng hợp đầy đủ

Quản trị tri thức cho Agent đòi hỏi cấu trúc dữ liệu chính xác và khả năng truy xuất đa mô thức:
- **Omnigraph (Bài 16):** Cơ sở dữ liệu đồ thị hoạt động trực tiếp trên [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|Object Storage]] (định dạng Lance), hỗ trợ phân nhánh (branching) kiểu Git và [[Radar — Cơ sở dữ liệu Đồ thị và Ontology|ontology]] có kiểu dữ liệu mạnh dành cho các agent chạy dài hạn.
- **EdgeQuake (Bài 50):** Giải pháp GraphRAG viết bằng Rust (lấy cảm hứng từ LightRAG), chỉ cần 1 file binary và PostgreSQL để chuyển đổi tài liệu thành đồ thị tri thức thông minh.
- **MaxKB (Bài 53) & Nao (Bài 57):** MaxKB hỗ trợ quy trình RAG doanh nghiệp, tích hợp sẵn MCP và mô hình riêng tư/công khai. Nao là framework mã nguồn mở dành riêng cho phân tích dữ liệu, tự động chuyển câu hỏi tiếng Anh tự nhiên thành biểu đồ trực quan và báo cáo minh bạch.

---

## Nguồn (4)
- [[2026-10-22_radar_ModernRelayomnigraph|ModernRelay/omnigraph]] · [link](https://github.com/ModernRelay/omnigraph)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)