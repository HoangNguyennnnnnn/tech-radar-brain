---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-26'
---

# Bộ nhớ dài hạn và Quản lý ngữ cảnh cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ nhớ dài hạn và Quản lý ngữ cảnh cho AI Agent]] · 3 nguồn · 🗓 2026-08-28

## Tổng hợp đầy đủ

- **[[Radar — Kỹ năng và Giao thức Kết nối cho AI Agent (MCP)|agentmemory]]**: Đây là giải pháp triển khai thực tế mở rộng mô hình LLM Wiki của Andrej Karpathy. Công cụ này bổ sung cơ chế chấm điểm độ tin cậy (confidence scoring), quản lý vòng đời bộ nhớ, đồ thị tri thức (knowledge graphs) và tìm kiếm lai (hybrid search). `agentmemory` hoạt động như một máy chủ bộ nhớ chạy ngầm, tương thích với Claude Code, GitHub Copilot CLI, Cursor, Gemini CLI, Codex CLI và bất kỳ MCP client nào. Quá trình thiết lập ban đầu được thực hiện tương tác qua npx để liên kết với các agent mong muốn.
- **MemPalace**: Hệ thống bộ nhớ AI ưu tiên cục bộ (local-first), lưu trữ nguyên văn lịch sử trò chuyện dưới dạng văn bản mà không thực hiện tóm tắt hay diễn dịch lại để tránh mất mát thông tin. Cấu trúc chỉ mục của MemPalace được chia thành các phân vùng logic (wings đại diện cho con người/dự án, rooms đại diện cho chủ đề, drawers chứa nội dung gốc) giúp giới hạn phạm vi tìm kiếm thay vì quét trên toàn bộ dữ liệu phẳng. Hệ thống sử dụng ChromaDB làm backend truy xuất mặc định và cam kết không gửi dữ liệu ra ngoài thiết bị trừ khi người dùng lựa chọn.
- **RuVector**: Substrate bộ nhớ gốc Rust dành cho các agent cần ghi nhớ xuyên suốt các phiên làm việc. RuVector kết hợp embedding ngữ nghĩa cục bộ, truy xuất vector vĩnh viễn, mối quan hệ đồ thị và học máy thích ứng từ kết quả ghi nhận thực tế (feedback learning). Công cụ này không yêu cầu máy chủ cơ sở dữ liệu hay API key ngoài, tự động tải và lưu cache mô hình all-MiniLM-L6-v2 cục bộ cho các tác vụ tìm kiếm ngữ nghĩa.

---

## Nguồn (3)
- [[2026-08-28_radar_rohitg00agentmemory|rohitg00/agentmemory]] · [link](https://github.com/rohitg00/agentmemory)
- [[2026-08-27_radar_MemPalacemempalace|MemPalace/mempalace]] · [link](https://github.com/MemPalace/mempalace)
- [[2026-08-25_radar_ruvnetRuVector|ruvnet/RuVector]] · [link](https://github.com/ruvnet/RuVector)

## Liên quan
- [[Radar — Bộ nhớ dài hạn & Đồ thị tri thức cho AI]]