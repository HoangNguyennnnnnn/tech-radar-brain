---
type: note
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-10-23'
---

# Hạ tầng Gateway, Analytics & RAG Doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng Gateway, Analytics & RAG Doanh nghiệp]] · 6 nguồn · 🗓 2026-10-20

## Tổng hợp đầy đủ

Hạ tầng quản lý, truy xuất và phân tích dữ liệu phục vụ cho việc [[LLM Serving|triển khai LLM]] ở cấp độ doanh nghiệp:
- **Otari (Mozilla AI)**: Đóng vai trò lớp trung gian giữa ứng dụng và nhà cung cấp mô hình. Otari xác thực yêu cầu, ẩn thông tin API key, áp đặt ngân sách chi tiêu trước khi gửi request và ghi lại lưu lượng sử dụng. Hỗ trợ định tuyến thiết lập chính sách dự phòng (failover) và kiểm tra an toàn.
- **EdgeQuake**: Giải pháp GraphRAG viết bằng Rust, chạy trên một file nhị phân duy nhất kết hợp PostgreSQL. Hệ thống chuyển đổi tài liệu thành đồ thị tri thức để cung cấp câu trả lời kèm trích dẫn nguồn chính xác thay vì chỉ tìm kiếm các đoạn văn bản tương đồng (vector similarity).
- **MaxKB 2.0**: Nền tảng agent doanh nghiệp nguồn mở phát triển bởi Tsinghua THUNLP và OpenBMB. Hệ thống hỗ trợ RAG tự động tách/vector hóa văn bản, thiết lập quy trình làm việc agentic workflow không cần viết code, hỗ trợ các mô hình riêng tư (DeepSeek, Llama, Qwen) lẫn mô hình thương mại.
- **nao & Repowise**: *nao* là framework đại lý phân tích dữ liệu mở, giúp xây dựng ngữ cảnh dữ liệu và tạo giao diện chat trực quan hóa dữ liệu. *Repowise* lập chỉ mục mã nguồn, đồ thị cuộc gọi (call graph) và lịch sử Git cục bộ; đạt độ chính xác đồ thị cuộc gọi từ 0.976 đến 0.995 trên Go và TypeScript mà không tốn chi phí gọi LLM.
- **llm-course**: Khóa học mã nguồn mở của mlabonne cung cấp lộ trình bài bản từ cơ bản (Toán, Python) đến kỹ sư xây dựng ứng dụng và đóng gói mô hình LLM.

---

## Nguồn (6)
- [[2026-10-20_radar_mozilla-aiotari|mozilla-ai/otari]] · [link](https://github.com/mozilla-ai/otari)
- [[2026-10-20_radar_mlabonnellm-course|mlabonne/llm-course]] · [link](https://github.com/mlabonne/llm-course)
- [[2026-10-15_radar_raphaelmansuyedgequake|raphaelmansuy/edgequake]] · [link](https://github.com/raphaelmansuy/edgequake)
- [[2026-10-15_radar_1Panel-devMaxKB|1Panel-dev/MaxKB]] · [link](https://github.com/1Panel-dev/MaxKB)
- [[2026-10-13_radar_getnaonao|getnao/nao]] · [link](https://github.com/getnao/nao)
- [[2026-10-13_radar_repowise-devrepowise|repowise-dev/repowise]] · [link](https://github.com/repowise-dev/repowise)

## Liên quan
- [[Radar — Hạ tầng & Gateway cho LLM]]