---
aliases:
- AgentENV
- Google AX
- Monty
- SmolVM
- Flue Framework
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-09-29'
---

# Môi trường thực thi, Sandbox & Điều phối Agent

> 📄 Thông tin · 5 nguồn · 🗓 🆕 Mới 2026-09-26

## Điểm chính

- Google giới thiệu AX, hệ thống điều phối khai báo (declarative orchestrator) giúp chạy hàng tỷ tác vụ Agent an toàn trong cụm máy chủ.
- [[Radar — Hạ tầng, Sandbox và Điều phối AI Agent|AgentENV]] (AENV) hỗ trợ chạy môi trường Agent quy mô lớn bằng Firecracker, phục vụ huấn luyện học tăng cường (RL) cho mô hình Kimi K3.
- Pydantic ra mắt Monty, một sandbox Python siêu nhẹ viết bằng Rust, khởi động dưới 1ms để thực thi mã do AI tạo ra mà không cần container.
- SmolVM cho phép đóng gói và chạy các máy ảo Linux tùy chỉnh cục bộ với thời gian khởi động lạnh dưới một giây.
- Flue Framework cung cấp bộ khung (harness framework) bằng TypeScript giúp lập trình viên thiết lập sandbox và cấp quyền tự trị cho Agent.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Môi trường thực thi, Sandbox & Điều phối Agent (chi tiết)|Môi trường thực thi, Sandbox & Điều phối Agent — chi tiết]]

## Nguồn (5)
- [[2026-09-26_radar_kvcache-aiAgentENV|kvcache-ai/AgentENV]] · [link](https://github.com/kvcache-ai/AgentENV)
- [[2026-09-26_radar_pydanticmonty|pydantic/monty]] · [link](https://github.com/pydantic/monty)
- [[2026-09-24_radar_googleax|google/ax]] · [link](https://github.com/google/ax)
- [[2026-09-22_radar_smol-machinessmolvm|smol-machines/smolvm]] · [link](https://github.com/smol-machines/smolvm)
- [[2026-09-21_radar_withastroflue|withastro/flue]] · [link](https://github.com/withastro/flue)

## Liên quan
- [[Radar — Hạ tầng và nền tảng vận hành AI Agent ở quy mô lớn]]
- [[Radar — Hạ tầng, Sandbox và Điều phối AI Agent]]
- [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent (chi tiết)]]
- [[Radar — Khung phát triển và Điều phối AI Agent (chi tiết)]]
- [[Radar — Khung phát triển và Điều phối AI Agent]]