---
source_count: 1
sources:
- 00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
---

# LLM Wiki App (nashsu)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_nashsullm_wiki_LLM_Wiki_is_a_cr.md`

**[[Large Language Model|LLM]] Wiki App** là một ứng dụng Desktop đa nền tảng (macOS, Windows, Linux) mã nguồn mở, được xây dựng dựa trên lý thuyết của [[LLM Wiki Pattern by Andrej Karpathy|LLM Wiki Pattern]]. Ứng dụng này tự động hóa việc biến các tài liệu của bạn thành một [[Knowledge base|cơ sở tri thức]] ([[Knowledge base]]) có tổ chức, liên kết chặt chẽ.

## Điểm khác biệt so với Bản gốc (Pattern của Karpathy)
Thay vì chỉ là một bản thiết kế trừu tượng dùng CLI, dự án này đã phát triển thành một ứng dụng hoàn chỉnh với giao diện 3 cột và nhiều tính năng mở rộng:

1. **Thêm `purpose.md`**: Ngoài `schema.md` (quy tắc cấu trúc), ứng dụng thêm `purpose.md` để định nghĩa mục tiêu, câu hỏi trọng tâm và phạm vi nghiên cứu của wiki.
2. **Two-Step [[Chain-of-Thought]] Ingest**: Quá trình nạp dữ liệu (Ingest) được chia làm 2 bước rõ ràng để tăng chất lượng:
   - *Bước 1 (Phân tích)*: Đọc nguồn, trích xuất entities, concepts, và phát hiện mâu thuẫn.
   - *Bước 2 (Tạo)*: Viết các file wiki, cập nhật `index.md`, `log.md`.
   - Có cơ chế cache SHA256 để bỏ qua các file không thay đổi.
3. **Async Review System**: Hệ thống duyệt không đồng bộ, LLM tự động gắn cờ các nội dung cần con người kiểm tra (nhân lực can thiệp mà không làm nghẽn tiến trình Ingest).

## Tính năng Nổi bật (Key Features)
- **[[Knowledge Graph]] & [[Community structure|Community Detection]]**: 
  - Mô hình đánh giá độ liên quan 4 tín hiệu (Direct link, Source overlap, Adamic-Adar, Type affinity).
  - Sử dụng [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] **Louvain** để tự động gộp cụm các mảng kiến thức.
- **Graph Insights**: Tự động phân tích biểu đồ để tìm ra các "Surprising Connections" (liên kết bất ngờ) và "Knowledge Gaps" (các điểm mù kiến thức, trang mồ côi).
- **Deep Research**: 
  - Tích hợp tìm kiếm web (Tavily, SerpApi, SearXNG). Khi phát hiện lỗ hổng kiến thức, LLM có thể tự động tạo query, tìm kiếm, tổng hợp và nạp (ingest) lại kết quả vào wiki.
- **Vector [[Semantic Search]]**: Hỗ trợ [[Semantic Search|tìm kiếm theo ngữ nghĩa]] thông qua [[Vector Database|LanceDB]] (tùy chọn) bên cạnh tìm kiếm từ khóa truyền thống (Tokenized search).
- **API & MCP Server**: Tích hợp sẵn Local HTTP API và MCP Server (cổng 19828) cho phép các AI Agents khác (như Claude Code) tương tác trực tiếp với wiki.
- **[[Multimodal AI|Multimodal]] & Multi-format**: Hỗ trợ bóc tách hình ảnh từ PDF, parse DOCX, PPTX, Excel, và có cả **Chrome Web Clipper** để lưu thẳng trang web vào wiki.

## Liên quan
- [[Wiki Compiler Implementations (Insight)]]