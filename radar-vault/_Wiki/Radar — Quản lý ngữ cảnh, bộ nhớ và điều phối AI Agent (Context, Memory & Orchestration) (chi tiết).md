---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-08-23
---

# Quản lý ngữ cảnh, bộ nhớ và điều phối AI Agent (Context, Memory & Orchestration) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Quản lý ngữ cảnh, bộ nhớ và điều phối AI Agent (Context, Memory & Orchestration)]] · 6 nguồn · 🗓 2026-08-23

## Tổng hợp đầy đủ

- **Lưu trữ ngữ cảnh và bộ nhớ thế hệ mới**:
  - `OpenViking` (27) là cơ sở dữ liệu ngữ cảnh tự tiến hóa cho [[AI Agent]]. Thay vì truy vấn vector dạng "hộp đen", nó lưu trữ bộ nhớ, tài nguyên và kỹ năng dưới dạng một hệ thống tệp ảo (giao thức `viking://`). Dữ liệu được chia làm 3 tầng: L0 (tóm tắt), L1 (tổng quan), L2 (chi tiết) để tải theo nhu cầu, giúp tiết kiệm token.
  - `OpenHuman` (24) hướng tới xây dựng một "siêu trí tuệ cá nhân" cục bộ, lưu trữ thông tin cuộc sống của người dùng vào SQLite dưới dạng cây bộ nhớ (Memory Tree) và Obsidian Wiki, hỗ trợ điều phối các luồng công việc phức tạp.
  - `Spacedrive` (7) là trình quản lý tệp đa nền tảng sử dụng hệ thống tệp phân tán ảo (VDFS) viết bằng Rust. Nó định danh tệp bằng mã băm BLAKE3, hỗ trợ đồng bộ P2P qua Iroh/QUIC và tích hợp màng lọc bảo vệ an toàn cho các AI agent khi truy cập tệp.
- **Quản trị và điều phối hạ tầng Agent**:
  - `OpenMetadata` (43) đóng vai trò là lớp ngữ cảnh mở (Open Context Layer) cho dữ liệu và AI, kết nối siêu dữ liệu kỹ thuật, chất lượng dữ liệu, dòng chảy dữ liệu (lineage) thành một đồ thị tri thức thống nhất, cung cấp ngữ cảnh có quản trị cho các hệ thống AI qua máy chủ MCP.
  - `Nasiko` (48) cung cấp một Developer Control Plane cho [[AI Agent]], giúp triển khai, định tuyến, bảo mật và giám sát lưu lượng giao tiếp giữa các agent (A2A) thông qua một tiến trình kiểm soát duy nhất, hỗ trợ xác thực TLS và thiết lập hạn mức (rate limits).
  - `Agent Substrate` (55) là môi trường runtime hiệu năng cao phục vụ triển khai agent quy mô lớn. Hệ thống quản lý vòng đời sandbox (hỗ trợ microVMs và gVisor), cho phép tạm dừng/khôi phục agent trong thời gian dưới một giây và tối ưu hóa tài nguyên bằng cách ánh xạ nhiều "actor" (agent) lên một số lượng ít "worker" thực thi.

## Nguồn (6)
- [[2026-08-23_radar_spacedriveappspacedrive|spacedriveapp/spacedrive]] · [link](https://github.com/spacedriveapp/spacedrive)
- [[2026-08-22_radar_tinyhumansaiopenhuman|tinyhumansai/openhuman]] · [link](https://github.com/tinyhumansai/openhuman)
- [[2026-08-22_radar_volcengineOpenViking|volcengine/OpenViking]] · [link](https://github.com/volcengine/OpenViking)
- [[2026-08-22_radar_open-metadataOpenMetadata|open-metadata/OpenMetadata]] · [link](https://github.com/open-metadata/OpenMetadata)
- [[2026-08-22_radar_Nasiko-Labsnasiko|Nasiko-Labs/nasiko]] · [link](https://github.com/Nasiko-Labs/nasiko)
- [[2026-08-21_radar_agent-substratesubstrate|agent-substrate/substrate]] · [link](https://github.com/agent-substrate/substrate)