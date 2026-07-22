---
source_count: 1
sources:
- 00_Inbox/2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud.md
status: review
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Wiki Compiler App (ussumant)

> Nguồn: `00_Inbox/2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud.md`

Dự án của **ussumant** là một bản cài đặt của mô hình [[Wiki Compiler]] và [[LLM Wiki Pattern by Andrej Karpathy]], được thiết kế dưới dạng một **Plugin cho Claude Code** (và tương thích với Codex).

## Đặc điểm nổi bật
- **Codebase Mode:** Không chỉ xử lý các file Markdown hay ghi chú, công cụ này có khả năng quét toàn bộ một kho mã nguồn (Codebase). Nó tự động tìm các file như `README.md`, `ARCHITECTURE.md`, file định nghĩa API, cấu hình Docker... để biên dịch thành một tài liệu kiến trúc tổng thể.
- **Tiết kiệm 90% Token:** Bằng cách biến hàng nghìn dòng code và log thành một vài trang Wiki cô đọng, [[Large Language Model|LLM]] chỉ cần đọc `INDEX.md` và các trang tóm tắt, giúp giảm đáng kể chi phí token mỗi lần khởi động phiên chat mới.
- **Coverage Indicators (Chỉ báo mức độ bao phủ):** Mỗi phần trong Wiki đều được AI gắn thẻ độ tin cậy (ví dụ: `[coverage: high -- 15 sources]`). Tính năng này giúp người đọc biết được đoạn nào có thể tin tưởng hoàn toàn vào Wiki, đoạn nào thiếu thông tin và cần phải quay lại đọc file mã nguồn gốc.
- **Graph Visualization:** Tích hợp tính năng vẽ [[Knowledge Graph]] trực tiếp trên trình duyệt bằng giao diện Canvas để khám phá các kết nối.
- **Auto-Sync Bookmarks:** Cung cấp công cụ lấy tự động (fetch) các bài lưu từ mạng xã hội X (Twitter) hay Readwise để biến chúng thành tài nguyên thô (raw sources).