---
source_count: 2
sources:
- '[[2026-07-24_How_to_Build_Karpathys_LLM_Wiki_The_Comp|2026-07-24 How to Build Karpathys
  LLM Wiki The Comp]]'
- '[[2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud|2026-06-20 GitHub - ussumantllm-wiki-compiler
  Claud]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Công cụ lập trình dòng lệnh tích hợp hỗ trợ quản lý wiki, ghi chú và tự động hóa quy trình tri thức."
aliases: ["Claude Code CLI", "Claude Code Environment"]
---

# Claude Code

Công cụ lập trình dòng lệnh tích hợp hỗ trợ các lệnh quản lý wiki, ghi chú và tự động hóa quy trình tri thức.

## Lệnh và Tích hợp Quy trình Wiki
Claude Code đóng vai trò môi trường thực thi chính cho [[LLM Wiki Compiler]] thông qua các lệnh tùy chỉnh:
- `/wiki-init`: Tự động nhận diện thư mục markdown và đề xuất cấu trúc bài viết tùy chỉnh; phiên bản nâng cao hỗ trợ cờ `--codebase` để quét mã nguồn 13, 33.
- `/wiki-global-init`: Khởi tạo wiki toàn cục mặc định tại `~/Knowledge` hoặc đường dẫn cấu hình `LLM_WIKI_GLOBAL_DIR` 34.
- `/wiki-compile`: Thực thi biên dịch tăng dần bằng cách chỉ xử lý các chủ đề có tệp nguồn thay đổi, đồng thời sinh tệp `schema.md` trong lần chạy đầu 35, 66, 69.
- `/wiki-ingest`: Đọc một tệp nguồn đơn lẻ, hiển thị các điểm đúc kết chính và cập nhật toàn bộ bài viết chủ đề liên quan 68.
- `/wiki-capture`: Lưu lại các URL kèm theo ngữ cảnh cụ thể, ghi dưới dạng tệp markdown kèm frontmatter vào thư mục `wiki-sources/captures/` 31, 32.
- `/wiki-lint`: Phát hiện các liên kết chéo bị thiếu giữa các chủ đề chia sẻ từ 3 tệp nguồn trở lên 52.
- `/wiki-migrate`: Phân tích các lần đọc khởi động trong `AGENTS.md` để xác định tệp nào đã được wiki bao phủ, giúp thay thế 10 trong tổng số 13 tệp đọc khởi động ban đầu 37, 71, 72.
- `/wiki-upgrade`: Tải xuống phiên bản mới nhất của plugin từ kho lưu trữ GitHub 77.

## Quản lý Tự động hóa và Đồng bộ Bên ngoài
Chế độ áp dụng plugin được quản lý bằng cách chỉnh sửa trường `mode` trong tệp cấu hình `.wiki-compiler.json` (được tạo bởi lệnh `/wiki-init`, sử dụng schema phiên bản 2) 38, 53, 75. 

Để đồng bộ nội dung bên ngoài như X bookmarks, hệ thống sử dụng **[[Field Theory CLI]]** — một công cụ mang giấy phép MIT yêu cầu Node.js phiên bản 20 trở lên và trình duyệt Chrome cho lần đồng bộ cookie đầu tiên 21, 22, 28, 29, 30. Tác vụ tự động đồng bộ nền chạy định kỳ hàng ngày vào lúc 03:00 giờ địa phương 23. Trên hệ điều hành macOS, tính năng này ghi cấu hình `launchd` vào `~/Library/LaunchAgents/dev.llm-wiki-compiler.x-sync.plist` 24. Người dùng có thể hủy lịch trình thông qua lệnh `/fetch-bookmarks schedule x --uninstall` hoặc dùng công cụ `launchctl unload` 26, 27.

## Liên quan
- [[Tài liệu Tích hợp Obsidian, CLI và Công cụ AI 2026]]
- [[Open-Source LLM Wiki Implementations and Guides]]
- [[Git Version Control for Wikis]]
- [[llmwiki (Compiler và Hệ sinh thái)]]