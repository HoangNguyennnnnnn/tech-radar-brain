---
type: note
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-10-24'
---

# Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI]] · 4 nguồn · 🗓 2026-08-06

## Tổng hợp đầy đủ

- **[[Radar — Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI|FalkorDB]]:** Cơ sở dữ liệu đồ thị đa khách thuê (multi-tenant) hiệu năng cao, được thiết kế riêng để làm Đồ thị Tri thức ([[Radar — Hệ thống RAG và Cơ sở dữ liệu đồ thị tri thức cho AI|Knowledge Graph]]) cho LLM (GraphRAG). Đây là cơ sở dữ liệu đồ thị thuộc tính đầu tiên tận dụng ma trận thưa để biểu diễn ma trận kề và sử dụng đại số tuyến tính để thực thi truy vấn, giúp đạt độ trễ cực thấp.
- **Code-Graph-RAG:** Giải pháp RAG chuyên dụng cho các kho mã nguồn lớn (monorepo). Hệ thống sử dụng Tree-sitter để phân tích cú pháp, lưu trữ cấu trúc mã nguồn vào Memgraph dưới dạng đồ thị. Công cụ hỗ trợ tìm kiếm và thay thế theo cấu trúc (Structural Search & Replace) thông qua ast-grep và theo dõi luồng dữ liệu (Data-Flow Tracing) để bám sát các giá trị biến qua các hàm và lời gọi I/O.
- **Graphify:** Một kỹ năng (`/graphify`) tương thích với Claude Code, Cursor, Codex và Gemini CLI. Công cụ này phân tích mã nguồn cục bộ bằng Tree-sitter để dựng đồ thị mà không cần gửi mã nguồn ra ngoài. Các tài liệu, [[Radar — Công cụ xử lý tài liệu & OCR|PDF]], hình ảnh sẽ được xử lý qua LLM để tạo các liên kết ngữ nghĩa. Mọi kết nối trong đồ thị đều được gắn nhãn rõ ràng là EXTRACTED (trích xuất trực tiếp) hoặc INFERRED (suy luận).
- **Production Agentic RAG Course (arXiv Paper Curator):** Khóa học thực hành xây dựng hệ thống trợ lý nghiên cứu học thuật tự động thu thập tài liệu từ arXiv. Lộ trình học tập tập trung vào việc xây dựng nền tảng tìm kiếm từ khóa BM25 vững chắc trước khi kết hợp với tìm kiếm vector (hybrid search), sử dụng các công cụ tiêu chuẩn công nghiệp như Docker, FastAPI, PostgreSQL, OpenSearch và Airflow.

---

## Nguồn (4)
- [[2026-08-06_radar_FalkorDBFalkorDB|FalkorDB/FalkorDB]] · [link](https://github.com/FalkorDB/FalkorDB)
- [[2026-08-05_radar_jamwithaiproduction-agentic-ra|jamwithai/production-agentic-rag-course]] · [link](https://github.com/jamwithai/production-agentic-rag-course)
- [[2026-08-05_radar_vitali87code-graph-rag|vitali87/code-graph-rag]] · [link](https://github.com/vitali87/code-graph-rag)
- [[2026-08-05_radar_Graphify-Labsgraphify|Graphify-Labs/graphify]] · [link](https://github.com/Graphify-Labs/graphify)

## Liên quan
- [[Radar — Nền tảng Cơ sở dữ liệu Graph, RAG và Phân tích Dữ liệu Doanh nghiệp]]
- [[Radar — -Hạ tầng dữ liệu & RAG cho AI-]]