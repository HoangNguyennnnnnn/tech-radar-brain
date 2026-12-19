---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-09-11'
---

# Môi trường Sandbox & Bảo mật cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent]] · 3 nguồn · 🗓 2026-07-31

## Tổng hợp đầy đủ

- **[[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|agent-browser]] ([[Radar — Bảo mật mã nguồn và An ninh mạng bằng AI|Vercel]] Labs)**: Công cụ CLI tự động hóa trình duyệt dành cho [[AI Agent]], được viết bằng Rust để tối ưu tốc độ. Công cụ hỗ trợ cài đặt toàn cục qua npm, Homebrew hoặc Cargo, tự động tải xuống phiên bản Chrome dành cho thử nghiệm (Chrome for Testing) và hỗ trợ cài đặt các thư viện hệ thống cần thiết trên Linux.
- **microsandbox**: Thư viện và môi trường chạy microVM cục bộ, nhanh chóng để thực thi các khối công việc không đáng tin cậy (như mã nguồn của người dùng, [[AI Agent]], plugin, trình thu thập dữ liệu). Công cụ hỗ trợ cô lập ở cấp độ phần cứng, tương thích với các hình ảnh container OCI tiêu chuẩn (từ [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]] Hub, GHCR), thời gian khởi động trung bình dưới 100 mili giây và hỗ trợ các SDK cho Rust, Python, [[Radar — Công cụ Lập trình, Tối ưu hóa và Đóng gói Ứng dụng|TypeScript]], Go.
- **[[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|nono]] (nolabs-ai)**: Giải pháp sandbox cho phép chạy các [[AI Agent]] (Claude Code, Codex, Pi, CoPilot, Hermes...) trong môi trường an toàn với đặc quyền tối thiểu mà không gặp độ trễ, không cần daemon, container hay máy ảo VM, và không tốn dung lượng đĩa. Dự án được phát triển bởi đội ngũ đứng sau Sigstore và hỗ trợ đầy đủ cho [[Radar — Công Cụ Tối Ưu Hệ Điều Hành, Mạng & Tối Ưu Máy Tính|macOS]], [[Radar — Phát hành máy chủ đồ họa X.Org Server 26.1.0|Linux]] và [[Radar — Hệ điều hành & Tương tác người dùng|Windows]] (WSL2).

---

## Nguồn (3)
- [[2026-07-31_radar_vercel-labsagent-browser|vercel-labs/agent-browser]] · [link](https://github.com/vercel-labs/agent-browser)
- [[2026-07-31_radar_superradcompanymicrosandbox|superradcompany/microsandbox]] · [link](https://github.com/superradcompany/microsandbox)
- [[2026-07-31_radar_nolabs-ainono|nolabs-ai/nono]] · [link](https://github.com/nolabs-ai/nono)

## Liên quan
- [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]]
- [[Radar — Trình duyệt ẩn danh & Tối ưu hóa cho AI Agent]]