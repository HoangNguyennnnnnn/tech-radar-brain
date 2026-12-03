---
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-08-21
---

# Xử lý tài liệu, RAG và Bộ nhớ cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xử lý tài liệu, RAG và Bộ nhớ cho AI]] · 4 nguồn · 🗓 2026-08-21

## Tổng hợp đầy đủ

- **LightRAG**: Khung RAG cải tiến giúp loại bỏ các nút thắt cổ chai khi xử lý tập dữ liệu lớn. Các tính năng mới (cập nhật đến năm 2026) bao gồm nhận diện tiêu đề thông minh cho file Word, tích hợp RagAnything để phân tích đa phương tiện, hỗ trợ 4 chiến lược chia nhỏ văn bản (Fix, Recursive, Vector, Paragraph) và cấu hình LLM riêng biệt theo từng vai trò (EXTRACT, QUERY, KEYWORDS, VLM).
- **Docling**: Công cụ phân tích tài liệu mạnh mẽ hỗ trợ đọc hiểu [[Radar — Dịch Thuật Tự Động, OCR & Xử Lý Tài Liệu Bằng AI|PDF]] nâng cao (bố cục trang, thứ tự đọc, cấu trúc bảng, công thức toán học). Docling xuất dữ liệu ra các định dạng Markdown, HTML hoặc JSON tổn hao bằng không (lossless JSON), dễ dàng tích hợp với LangChain, LlamaIndex và Crew AI. Phiên bản mới hỗ trợ phân tích cả file video.
- **Memvid**: Hệ thống bộ nhớ AI di động đóng gói toàn bộ dữ liệu, embedding và siêu dữ liệu vào một tệp duy nhất. Lấy cảm hứng từ mã hóa video, Memvid tổ chức bộ nhớ dưới dạng chuỗi "Smart Frames" bất biến, đạt độ chính xác vượt trội (+35% trên benchmark LoCoMo) và độ trễ truy xuất cực thấp (0.025ms P50) mà không cần cơ sở dữ liệu vector phức tạp.
- **PipesHub**: Nền tảng AI nơi làm việc mã nguồn mở, cung cấp khả năng tìm kiếm nhận diện quyền truy cập (permission-aware search), truy xuất dựa trên đồ thị tri thức và tích hợp hơn 50 cổng kết nối dữ liệu doanh nghiệp để xây dựng các ứng dụng RAG và MCP server an toàn.

## Nguồn (4)
- [[2026-08-21_radar_HKUDSLightRAG|HKUDS/LightRAG]] · [link](https://github.com/HKUDS/LightRAG)
- [[2026-08-19_radar_pipeshub-aipipeshub-ai|pipeshub-ai/pipeshub-ai]] · [link](https://github.com/pipeshub-ai/pipeshub-ai)
- [[2026-08-19_radar_memvidmemvid|memvid/memvid]] · [link](https://github.com/memvid/memvid)
- [[2026-08-19_radar_docling-projectdocling|docling-project/docling]] · [link](https://github.com/docling-project/docling)