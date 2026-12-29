---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-29
---

# Hệ thống ghi sổ kế toán kép Beancount.io — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ thống ghi sổ kế toán kép Beancount.io]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

[[Radar — Hệ thống ghi sổ kế toán kép Beancount.io|Beancount.io]] (tài khoản bex-co) ra mắt nền tảng quản lý tài chính cá nhân và doanh nghiệp áp dụng nguyên lý ghi sổ kép bằng văn bản thuần. Khác với các phần mềm kế toán truyền thống lưu dữ liệu trong cơ sở dữ liệu đóng, Beancount lưu trữ toàn bộ lịch sử giao dịch vào tệp tin văn bản `.bean`. Cấu trúc này cho phép người dùng dễ dàng đọc, chỉnh sửa, so sánh sự thay đổi (diff) và sao lưu dữ liệu bằng công cụ Git. 

Hệ sinh thái của Beancount.io bao gồm một CLI cài đặt nhanh, ứng dụng di động trên iOS/Android phát triển bằng React Native kết hợp Expo, và giao diện web hiển thị báo cáo tài chính trực quan. Đặc biệt, hệ thống tích hợp sẵn bộ kỹ năng dành cho các mô hình [[AI Agent]] (Claude Code, Codex) và máy chủ MCP (Model Context Protocol) cho phép giao tác vụ tự động hạch toán sổ sách cho AI.

---

## Nguồn (1)
- [[2026-12-29_radar_bex-cobeancount-io|bex-co/beancount-io]] · [link](https://github.com/bex-co/beancount-io)