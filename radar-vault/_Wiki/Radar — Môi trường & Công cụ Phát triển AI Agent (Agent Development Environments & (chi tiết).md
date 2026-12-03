---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-10-03'
---

# Môi trường & Công cụ Phát triển AI Agent (Agent Development Environments & — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường & Công cụ Phát triển AI Agent (Agent Development Environments &]] · 6 nguồn · 🗓 2026-09-14

## Tổng hợp đầy đủ

- **Môi trường desktop cho Agent**:
  - `stablyai/orca`: Môi trường phát triển Agent (ADE) hỗ trợ chạy song song các coding agent. Orca cho phép phân bổ một prompt đến 5 agent trên các nhánh git worktree độc lập để so sánh kết quả. Nó tích hợp terminal WebGL, chế độ thiết kế (Design Mode) để gửi HTML/CSS/screenshot trực tiếp vào prompt, và ứng dụng di động để theo dõi tiến độ.
  - `vastsa/PI-Desktop`: Không gian làm việc desktop local-first (Electron + Rust) dành cho coding agent. Người dùng có thể tự cấu hình mô hình (OpenAI, Anthropic, local), quản lý phiên làm việc dài hạn và kiểm soát quyền thực thi lệnh của agent.
- **Framework lập trình**: `BuilderIO/agent-native` là framework TypeScript mã nguồn mở giúp xây dựng ứng dụng có giao diện tương tác với agent. Thay vì bắt agent click chuột trên UI, framework này sử dụng một lớp hành động chung (shared actions) được định nghĩa một lần để cả agent (dưới dạng công cụ) và UI (dưới dạng code) cùng gọi, đồng thời đồng bộ hóa dữ liệu và trạng thái trang hiện tại.
- **Giám sát và Đánh giá mã nguồn**:
  - `git-ai-project/git-ai`: Tiện ích mở rộng Git giúp theo dõi nguồn gốc của từng dòng code do AI tạo ra, liên kết trực tiếp dòng code với agent, mô hình và prompt tương ứng mà không thay đổi quy trình commit thông thường.
  - `persiyanov/herdr-reviewr`: Bảng duyệt code và xem file tích hợp cho công cụ `herdr`, cho phép người dùng nhận xét trực tiếp trên các dòng diff trong terminal và gửi phản hồi lại cho agent.
  - `akitaonrails/ai-usagebar`: Widget Waybar và giao diện TUI viết bằng Rust giúp theo dõi dung lượng và số dư tài khoản của các dịch vụ AI (Claude, GPT, Copilot, OpenRouter, [[Radar — Công cụ hỗ trợ lập trình, Kiểm thử & Bảo mật bằng AI|DeepSeek]], v.v.).

---

## Nguồn (6)
- [[2026-09-14_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-09-14_radar_BuilderIOagent-native|BuilderIO/agent-native]] · [link](https://github.com/BuilderIO/agent-native)
- [[2026-09-13_radar_git-ai-projectgit-ai|git-ai-project/git-ai]] · [link](https://github.com/git-ai-project/git-ai)
- [[2026-09-12_radar_persiyanovherdr-reviewr|persiyanov/herdr-reviewr]] · [link](https://github.com/persiyanov/herdr-reviewr)
- [[2026-09-12_radar_akitaonrailsai-usagebar|akitaonrails/ai-usagebar]] · [link](https://github.com/akitaonrails/ai-usagebar)
- [[2026-09-11_radar_vastsaPI-Desktop|vastsa/PI-Desktop]] · [link](https://github.com/vastsa/PI-Desktop)

## Liên quan
- [[Radar — Nền tảng và Công cụ Phát triển AI Agent]]