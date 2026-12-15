---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Hạ tầng Gateway, Analytics & RAG Doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Gateway, Analytics & RAG Doanh nghiệp]] · 7 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Hạ tầng quản lý, truy xuất và phân tích dữ liệu phục vụ cho việc [[LLM Serving|triển khai LLM]] ở cấp độ doanh nghiệp:
- **Otari (Mozilla AI)**: Đóng vai trò lớp trung gian giữa ứng dụng và nhà cung cấp mô hình. Otari xác thực yêu cầu, ẩn thông tin API key, áp đặt ngân sách chi tiêu trước khi gửi request và ghi lại lưu lượng sử dụng. Hỗ trợ định tuyến thiết lập chính sách dự phòng (failover) và kiểm tra an toàn.
- **EdgeQuake**: Giải pháp GraphRAG viết bằng Rust, chạy trên một file nhị phân duy nhất kết hợp PostgreSQL. Hệ thống chuyển đổi tài liệu thành đồ thị tri thức để cung cấp câu trả lời kèm trích dẫn nguồn chính xác thay vì chỉ tìm kiếm các đoạn văn bản tương đồng (vector similarity).
- **MaxKB 2.0**: Nền tảng agent doanh nghiệp nguồn mở phát triển bởi Tsinghua THUNLP và OpenBMB. Hệ thống hỗ trợ RAG tự động tách/vector hóa văn bản, thiết lập quy trình làm việc agentic workflow không cần viết code, hỗ trợ các mô hình [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] (DeepSeek, Llama, Qwen) lẫn mô hình thương mại.
- **nao & Repowise**: *nao* là framework đại lý phân tích dữ liệu mở, giúp xây dựng ngữ cảnh dữ liệu và tạo giao diện chat trực quan hóa dữ liệu. *Repowise* lập chỉ mục mã nguồn, đồ thị cuộc gọi (call graph) và lịch sử Git cục bộ; đạt độ chính xác đồ thị cuộc gọi từ 0.976 đến 0.995 trên Go và TypeScript mà không tốn chi phí gọi LLM.
- **llm-course**: Khóa học mã nguồn mở của mlabonne cung cấp lộ trình bài bản từ cơ bản (Toán, Python) đến kỹ sư xây dựng ứng dụng và đóng gói mô hình LLM.
---
- **[[Radar — Hạ tầng Gateway, Analytics & RAG Doanh nghiệp|Omnigraph]]**: Cơ sở dữ liệu đồ thị native trên object-storage cho phép nhiều Agent chia sẻ một mô hình thế giới có định kiểu (typed ontology). Hỗ trợ tìm kiếm kết hợp (Vector + BM25 + Traversal đồ thị), cơ chế phân nhánh/gộp (branch/merge) kiểu Git và chính sách bảo mật Cedar.
- **EdgeQuake & MaxKB**: EdgeQuake triển khai GraphRAG viết bằng Rust (chạy trên [[Radar — Công cụ dữ liệu — Postgres serverless, DuckDB tăng tốc GPU, chuỗi thời gian|Postgres]]), biến tài liệu thành đồ thị tri thức để đưa ra câu trả lời kèm nguồn dẫn chính xác. MaxKB (Max Knowledge Brain) là nền tảng Agent doanh nghiệp mã nguồn mở tích hợp đường ống RAG, xử lý tài liệu/website, quy trình Agentic và công cụ MCP.
- **Phân tích Dữ liệu và Mã nguồn**: `nao` là framework Agent phân tích dữ liệu mở, cho phép dựng ngữ cảnh dữ liệu qua CLI và triển khai giao diện chat để người dùng truy vấn/trực quan hóa dữ liệu. `Repowise` đánh chỉ mục mã nguồn, đồ thị cuộc gọi (call graph), lịch sử Git và thiết kế kiến trúc tại máy cục bộ, giúp Agent nắm bắt [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn|codebase]] mà không mất [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|chi phí LLM]] để tìm hiểu lại.
Quản trị tri thức cho Agent đòi hỏi cấu trúc dữ liệu chính xác và khả năng truy xuất đa mô thức:
- **Omnigraph (Bài 16):** Cơ sở dữ liệu đồ thị hoạt động trực tiếp trên [[Radar — Cơ sở dữ liệu và Bộ nhớ tối ưu cho AI|Object Storage]] (định dạng Lance), hỗ trợ phân nhánh (branching) kiểu Git và [[Radar — Cơ sở dữ liệu Đồ thị và Ontology|ontology]] có kiểu dữ liệu mạnh dành cho các agent chạy dài hạn.
- **EdgeQuake (Bài 50):** Giải pháp GraphRAG viết bằng Rust (lấy cảm hứng từ LightRAG), chỉ cần 1 file binary và PostgreSQL để chuyển đổi tài liệu thành đồ thị tri thức thông minh.
- **MaxKB (Bài 53) & Nao (Bài 57):** MaxKB hỗ trợ quy trình RAG doanh nghiệp, tích hợp sẵn MCP và mô hình riêng tư/công khai. Nao là framework mã nguồn mở dành riêng cho phân tích dữ liệu, tự động chuyển câu hỏi tiếng Anh tự nhiên thành biểu đồ trực quan và báo cáo minh bạch.

## Nguồn (7)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-20_radar_mlabonnellm-course|mlabonne/llm-course]] · [link](https://github.com/mlabonne/llm-course)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)
- [[2026-10-22_radar_ModernRelayomnigraph|ModernRelay/omnigraph]] · [link](https://github.com/ModernRelay/omnigraph)