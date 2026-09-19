---
source_count: 1
sources:
- '[[2026-06-20_GitHub_-_ussumantllm-wiki-compiler_Claud|2026-06-20 GitHub - ussumantllm-wiki-compiler
  Claud]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Công cụ dòng lệnh mã nguồn mở dùng để đồng bộ nội dung từ các nền tảng bên ngoài như X bookmarks vào hệ thống tri thức cá nhân."
aliases: ["Field Theory Tool"]
---

# Field Theory CLI

Công cụ dòng lệnh mang giấy phép MIT dùng để đồng bộ nội dung ngoài (như X bookmarks) vào hệ thống tri thức.

## Yêu cầu Hệ thống và Vận hành
Field Theory CLI là phần mềm mã nguồn mở được phân phối dưới giấy phép MIT, phục vụ việc đồng bộ dữ liệu từ các nền tảng bên ngoài vào hệ sinh thái quản lý tri thức 22, 28. 

Để vận hành công cụ này, hệ thống yêu cầu môi trường **Node.js** phiên bản 20 trở lên 21, 29. Đối với lần đồng bộ đầu tiên đối với dữ liệu từ mạng xã hội X (Twitter), trình duyệt **Chrome** là bắt buộc để xác thực cookie người dùng 30. 

Lịch trình đồng bộ tự động chạy ngầm mỗi ngày vào lúc 03:00 giờ địa phương 23. Người quản trị có thể thiết lập hoặc gỡ bỏ lịch trình thông qua các lệnh tích hợp của [[Claude Code]] hoặc quản lý trực tiếp tệp cấu hình `launchd` trên macOS tại `~/Library/LaunchAgents/dev.llm-wiki-compiler.x-sync.plist` và công cụ `launchctl unload` 24, 26, 27.