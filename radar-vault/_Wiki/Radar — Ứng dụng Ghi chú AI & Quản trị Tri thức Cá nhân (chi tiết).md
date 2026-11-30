---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-11-30
---

# Ứng dụng Ghi chú AI & Quản trị Tri thức Cá nhân — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng Ghi chú AI & Quản trị Tri thức Cá nhân]] · 3 nguồn · 🗓 2026-11-30

## Tổng hợp đầy đủ

Ứng dụng quản lý tri thức cá nhân (PKM) tập trung vào quyền riêng tư dữ liệu và khả năng tích hợp AI:
- **EdgeEver**: Giữ giao diện 3 ngăn truyền thống (Tree View - Note List - Editor), cho phép đồng bộ đa nền tảng, tích hợp trình cắt web (web clipper) và MCP server. Triển khai miễn phí hoàn toàn dựa trên hạn mức free tier của Cloudflare hoặc tự host bằng Docker.
- **anarlog**: Ứng dụng ghi chú cuộc họp ưu tiên tính riêng tư (local-first). Không sử dụng bot tham gia room họp; âm thanh được ghi lại trực tiếp từ thiết bị, chuyển thành văn bản bằng mô hình Whisper chạy trên máy tính và lưu trữ dữ liệu dưới dạng tệp SQLite và tệp Markdown.
- **obsidian-second-brain (với Crew feature)**: Cho phép các [[AI Agent]] như Claude Code, Codex, Cursor và Grok Bot dùng chung một sổ nhật ký (`logbook`) trong vault Obsidian. Các agent có thể đọc nhật ký công việc của nhau, ghi lại bài học kinh nghiệm để con người duyệt trước khi chuyển thành quy tắc cố định.

---

## Nguồn (3)
- [[2026-11-21_radar_tianma-ifedgeever|tianma-if/edgeever]] · [link](https://github.com/tianma-if/edgeever)
- [[2026-11-02_radar_fastreplanarlog|fastrepl/anarlog]] · [link](https://github.com/fastrepl/anarlog)
- [[2026-10-28_radar_eugeniughelburobsidian-second-|eugeniughelbur/obsidian-second-brain]] · [link](https://github.com/eugeniughelbur/obsidian-second-brain)