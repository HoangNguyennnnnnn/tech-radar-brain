---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-10-09
---

# Giao thức Model Context Protocol (MCP) và Tích hợp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giao thức Model Context Protocol (MCP) và Tích hợp]] · 2 nguồn · 🗓 2026-10-09

## Tổng hợp đầy đủ

Model Context Protocol (MCP) là một giao thức mở do Anthropic khởi xướng nhằm chuẩn hóa cách thức các mô hình AI tương tác với các công cụ và dữ liệu ngoại vi. SDK Python chính thức của MCP (hỗ trợ Python 3.10+) cho phép các nhà phát triển tạo ra một máy chủ MCP chỉ với khoảng 15 dòng mã, hỗ trợ đầy đủ các phương thức truyền tải tiêu chuẩn như stdio, Streamable HTTP và SSE. Một trong những ứng dụng thực tế nổi bật của giao thức này là sentry-mcp từ Sentry. Đây là một dịch vụ trung gian (middleware) kết nối trực tiếp với API của Sentry, được thiết kế đặc biệt cho các tác vụ gỡ lỗi của AI agent. Khi được tích hợp dưới dạng plugin cho Claude Code, [[Radar — Giao thức Model Context Protocol (MCP) & Tích hợp Hệ thống cho AI|sentry-mcp]] cho phép mô hình tự động ủy quyền cho một subagent chuyên trách để truy vấn, phân tích các lỗi, dấu vết hiệu năng (traces) và đưa ra giải pháp khắc phục trực tiếp trong luồng làm việc của lập trình viên.

---

## Nguồn (2)
- [[2026-10-05_radar_getsentrytoolkit|getsentry/toolkit]] · [link](https://github.com/getsentry/toolkit)
- [[2026-10-05_radar_modelcontextprotocolpython-sdk|modelcontextprotocol/python-sdk]] · [link](https://github.com/modelcontextprotocol/python-sdk)