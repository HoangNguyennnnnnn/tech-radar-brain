---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-14
---

# Công cụ Nghiên cứu & Học thuật hỗ trợ bởi AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Nghiên cứu & Học thuật hỗ trợ bởi AI]] · 6 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

# KẾT QUẢ (bản đã tích hợp = giữ hết cũ + thêm mới):

- **[[Radar — Công cụ Nghiên cứu & Học thuật hỗ trợ bởi AI|Hyperresearch]] (`jordan-gibbs/hyperresearch`)**: Khung vận hành nghiên cứu sâu (Deep Research) này sử dụng một đường ống (pipeline) 16 bước thích ứng theo phân tầng để thực hiện nghiên cứu sâu và tạo ra các báo cáo được kiểm định nghiêm ngặt. Trong một lần chạy, nó có thể quét và tổng hợp từ hơn 250 nguồn tài liệu. Điểm đặc biệt của Hyperresearch là cơ chế kiểm tra trích dẫn nghiêm ngặt (cite-checker) để ngăn chặn thông tin ảo tưởng và thuật toán phát hiện độc lập (bộ lọc trùng lặp) để loại bỏ các bài viết sao chép từ cùng một thông cáo báo chí hoặc các nguồn trùng lặp khác.
- **llm-for-zotero (`yilewang/llm-for-zotero`)**: Hệ thống tác nhân nghiên cứu này mang các mô hình ngôn ngữ lớn hoạt động trực tiếp bên trong trình đọc Zotero. Người dùng có thể trò chuyện với tệp PDF hiện tại, văn bản được chọn, hình ảnh, ảnh chụp màn hình, hoặc so sánh nhiều bài báo đang mở. Hệ thống hỗ trợ các mô hình cục bộ tương thích với OpenAI hoặc các dịch vụ đám mây như Claude Code. Các câu trả lời được liên kết trực tiếp với đoạn văn bản gốc trong tài liệu, có thể lưu ghi chú trực tiếp vào Zotero hoặc xuất sang các thư mục Markdown cục bộ như Obsidian hoặc Logseq. Ngoài ra, chế độ Agent Mode cho phép thực hiện các tác vụ đọc, tìm kiếm, gắn thẻ và tổ chức thư viện trên quy mô lớn.
- **Feynman**: Tác nhân nghiên cứu AI mã nguồn mở này được phân phối dưới dạng một gói cài đặt độc lập đi kèm với môi trường chạy Node.js riêng. Người dùng có thể cài đặt nhanh qua một dòng lệnh Bash hoặc PowerShell. Feynman hỗ trợ cập nhật các gói Pi bên trong môi trường của nó mà không làm ảnh hưởng đến hệ thống máy chủ.
- **supermemoryai/supermemory**: Công cụ quản lý bộ nhớ dài hạn giúp giải quyết vấn đề AI bị mất ngữ cảnh giữa các phiên trò chuyện. Hệ thống tự động trích xuất sự thật, xây dựng hồ sơ người dùng (tốc độ ~50ms), xử lý mâu thuẫn thông tin và tích hợp các cổng kết nối đa dạng (Google Drive, Gmail, Notion, GitHub). Dự án hiện dẫn đầu các bảng xếp hạng bộ nhớ AI uy tín như LongMemEval, LoCoMo, và ConvoMem.
- **Quản lý siêu dữ liệu và Đồ thị tri thức**:
  - `datahub-project/datahub`: Nền tảng danh mục dữ liệu AI mã nguồn mở tích hợp "[[Radar — Nền Tảng AI Doanh Nghiệp & Giao Diện Tương Tác Sinh Tạo|Analytics Agent]]" mới cho phép đặt câu hỏi bằng ngôn ngữ tự nhiên để nhận về mã [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] và biểu đồ, đồng thời hỗ trợ kết nối với Cursor/[[Radar — Giao thức MCP (Model Context Protocol) & Ứng dụng Bảo mật, Tích hợp Hệ thống|Claude Desktop]] qua giao thức Model Context Protocol (MCP).
  - `FalkorDB/FalkorDB`: Cơ sở dữ liệu đồ thị đa người dùng (multi-tenant) sử dụng ma trận thưa (sparse matrices) và đại số tuyến tính để truy vấn, hướng tới việc cung cấp Đồ thị tri thức (Knowledge Graph) độ trễ thấp cho các ứng dụng GraphRAG.

## Nguồn (6)
- [[2026-09-13_radar_jordan-gibbshyperresearch|jordan-gibbs/hyperresearch]] · [link](https://github.com/jordan-gibbs/hyperresearch)
- [[2026-09-13_radar_datahub-projectdatahub|datahub-project/datahub]] · [link](https://github.com/datahub-project/datahub)
- [[2026-09-13_radar_FalkorDBFalkorDB|FalkorDB/FalkorDB]] · [link](https://github.com/FalkorDB/FalkorDB)
- [[2026-09-12_radar_yilewangllm-for-zotero|yilewang/llm-for-zotero]] · [link](https://github.com/yilewang/llm-for-zotero)
- [[2026-09-11_radar_supermemoryaisupermemory|supermemoryai/supermemory]] · [link](https://github.com/supermemoryai/supermemory)
- [[2026-09-10_radar_advaitpaliwalfeynman|advaitpaliwal/feynman]] · [link](https://github.com/advaitpaliwal/feynman)