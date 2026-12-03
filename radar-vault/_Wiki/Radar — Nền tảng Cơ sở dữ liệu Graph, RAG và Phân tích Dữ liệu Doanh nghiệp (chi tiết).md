---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 5
---

# Nền tảng Cơ sở dữ liệu Graph, RAG và Phân tích Dữ liệu Doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng Cơ sở dữ liệu Graph, RAG và Phân tích Dữ liệu Doanh nghiệp]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

- **[[Radar — Nền tảng Cơ sở dữ liệu Graph, RAG và Phân tích Dữ liệu Doanh nghiệp|Omnigraph]]**: Cơ sở dữ liệu đồ thị native trên object-storage cho phép nhiều Agent chia sẻ một mô hình thế giới có định kiểu (typed ontology). Hỗ trợ tìm kiếm kết hợp (Vector + BM25 + Traversal đồ thị), cơ chế phân nhánh/gộp (branch/merge) kiểu Git và chính sách bảo mật Cedar.
- **EdgeQuake & MaxKB**: EdgeQuake triển khai GraphRAG viết bằng Rust (chạy trên Postgres), biến tài liệu thành đồ thị tri thức để đưa ra câu trả lời kèm nguồn dẫn chính xác. MaxKB (Max Knowledge Brain) là nền tảng Agent doanh nghiệp mã nguồn mở tích hợp đường ống RAG, xử lý tài liệu/website, quy trình Agentic và công cụ MCP.
- **Phân tích Dữ liệu và Mã nguồn**: `nao` là framework Agent phân tích dữ liệu mở, cho phép dựng ngữ cảnh dữ liệu qua CLI và triển khai giao diện chat để người dùng truy vấn/trực quan hóa dữ liệu. `Repowise` đánh chỉ mục mã nguồn, đồ thị cuộc gọi (call graph), lịch sử Git và thiết kế kiến trúc tại máy cục bộ, giúp Agent nắm bắt codebase mà không mất chi phí LLM để tìm hiểu lại.
---
Quản trị tri thức cho Agent đòi hỏi cấu trúc dữ liệu chính xác và khả năng truy xuất đa mô thức:
- **Omnigraph (Bài 16):** Cơ sở dữ liệu đồ thị hoạt động trực tiếp trên [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|Object Storage]] (định dạng Lance), hỗ trợ phân nhánh (branching) kiểu Git và [[Radar — Cơ sở dữ liệu Đồ thị và Ontology|ontology]] có kiểu dữ liệu mạnh dành cho các agent chạy dài hạn.
- **EdgeQuake (Bài 50):** Giải pháp GraphRAG viết bằng Rust (lấy cảm hứng từ LightRAG), chỉ cần 1 file binary và PostgreSQL để chuyển đổi tài liệu thành đồ thị tri thức thông minh.
- **MaxKB (Bài 53) & Nao (Bài 57):** MaxKB hỗ trợ quy trình RAG doanh nghiệp, tích hợp sẵn MCP và mô hình riêng tư/công khai. Nao là framework mã nguồn mở dành riêng cho phân tích dữ liệu, tự động chuyển câu hỏi tiếng Anh tự nhiên thành biểu đồ trực quan và báo cáo minh bạch.

## Nguồn (5)
- [[2026-10-22_radar_ModernRelayomnigraph|ModernRelay/omnigraph]] · [link](https://github.com/ModernRelay/omnigraph)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
