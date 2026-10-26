---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-15
---

# Hệ sinh thái AI Agent & Công cụ điều phối đa Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ sinh thái AI Agent & Công cụ điều phối đa Agent]] · 7 nguồn · 🗓 2026-08-15

## Tổng hợp đầy đủ

- **pacifio/[[Radar — Hệ điều hành và Khung điều phối AI Agent|atlas]]**: Công cụ kiểm soát mã nguồn (source control) dành riêng cho các coding agent. Cho phép chạy song song nhiều agent (Claude Code, Codex), theo dõi các thay đổi trên codebase và chia sẻ bộ nhớ/ngữ cảnh cục bộ (local-first) để tránh tình trạng agent bị quên thông tin khi chuyển đổi tab.
- **OpenHands Agent Canvas**: Trung tâm điều khiển nhà phát triển tự lưu trữ (self-hosted) dành cho các coding agent và tự động hóa. Hỗ trợ chạy OpenHands, Claude Code, Codex, [[Radar — Nền tảng và Công cụ Phát triển AI Agent|Gemini]] trên các môi trường cục bộ, [[Radar — Công cụ phát triển & Hạ tầng phần mềm|Docker]], VM hoặc đám mây, đồng thời tích hợp tự động hóa với Slack, GitHub, Linear.
- **paradigmxyz/centaur**: Hạ tầng agent dùng chung cho các đội ngũ công nghệ, hoạt động trực tiếp trên Slack. Mỗi cuộc hội thoại chạy trong một sandbox Kubernetes (hoặc k3s cục bộ) cô lập, hỗ trợ các công cụ CLI như Claude Code, Codex và cho phép chia sẻ plugin công cụ bằng Python.
- **omnigent-ai/[[Radar — Hệ điều hành và Môi trường quản lý AI Agent|omnigent]]**: Khung điều phối (meta-harness) mã nguồn mở cho phép quản lý đồng thời Claude Code, Codex, Cursor, Pi. Hỗ trợ đồng bộ hóa phiên làm việc theo thời gian thực trên nhiều thiết bị (terminal, trình duyệt, điện thoại).
- **holaboss-ai/holaOS**: Không gian làm việc [[AI Agent]] cục bộ (local-first), cho phép chạy song song Claude Code, Codex và holaOS trên cùng một tệp dữ liệu, bộ nhớ chia sẻ và hơn 100 công cụ tích hợp.
- **stablyai/orca**: Môi trường phát triển agent (ADE) hỗ trợ chạy song song các agent trên các nhánh làm việc (worktree) Git cô lập để so sánh kết quả. Tích hợp terminal WebGL, chế độ thiết kế (Design Mode) để gửi trực tiếp HTML/CSS/ảnh chụp màn hình vào prompt của agent, và ứng dụng đồng hành trên di động.
- **garrytan/gbrain**: Lớp xử lý tri thức do Garry Tan (CEO Y Combinator) phát triển cho các agent OpenClaw và Hermes của mình. Hệ thống tự động tổng hợp thông tin, duyệt đồ thị và phân tích khoảng trống dữ liệu từ các nguồn như cuộc họp, email, tweet, cuộc gọi; hỗ trợ phân quyền truy cập dữ liệu theo tài khoản người dùng trong doanh nghiệp.

---

## Nguồn (7)
- [[2026-08-15_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-08-15_radar_OpenHandsOpenHands|OpenHands/OpenHands]] · [link](https://github.com/OpenHands/OpenHands)
- [[2026-08-13_radar_paradigmxyzcentaur|paradigmxyz/centaur]] · [link](https://github.com/paradigmxyz/centaur)
- [[2026-08-13_radar_omnigent-aiomnigent|omnigent-ai/omnigent]] · [link](https://github.com/omnigent-ai/omnigent)
- [[2026-08-13_radar_holaboss-aiholaOS|holaboss-ai/holaOS]] · [link](https://github.com/holaboss-ai/holaOS)
- [[2026-08-11_radar_stablyaiorca|stablyai/orca]] · [link](https://github.com/stablyai/orca)
- [[2026-08-11_radar_garrytangbrain|garrytan/gbrain]] · [link](https://github.com/garrytan/gbrain)