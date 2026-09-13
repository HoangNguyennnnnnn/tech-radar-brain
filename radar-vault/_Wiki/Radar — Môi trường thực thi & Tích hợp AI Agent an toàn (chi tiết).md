---
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-13'
---

# Môi trường thực thi & Tích hợp AI Agent an toàn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn]] · 4 nguồn · 🗓 2026-07-24

## Tổng hợp đầy đủ

- **Môi trường thực thi an toàn**: `OpenShell` của [[NVIDIA]] cung cấp các hộp cát (sandbox) được quản lý bằng chính sách YAML khai báo để ngăn chặn truy cập tệp trái phép, rò rỉ dữ liệu và hoạt động mạng không kiểm soát. Nó hỗ trợ chạy cục bộ qua Docker, Podman hoặc MicroVM.
- **Kiểm soát quyền hạn**: `Corsair` giải quyết rủi ro khi cấp quyền cho agent truy cập ứng dụng. Ví dụ, khi agent muốn gửi email qua Gmail, Corsair sẽ chặn hành động và yêu cầu người dùng phê duyệt (permission request) trước khi thực hiện.
- **Cộng tác và Tích hợp**: `Buzz` là một không gian làm việc tự lưu trữ (self-hostable) nơi con người và [[AI Agent]] chia sẻ chung phòng làm việc. Mọi tin nhắn, phản hồi, bước quy trình và sự kiện git đều được ký và lưu trữ dưới dạng nhật ký sự kiện Nostr. `AstrBot` hỗ trợ kết nối với các nền tảng LLM và Agent lớn (Dify, Coze, Bailian), cung cấp hơn 1000 plugin cài đặt một cú nhấp chuột và tích hợp sẵn [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent|sandbox]] để thực thi mã an toàn.

## Nguồn (4)
- [[2026-07-23_radar_corsairdevcorsair|corsairdev/corsair]] · [link](https://github.com/corsairdev/corsair)
- [[2026-07-23_radar_blockbuzz|block/buzz]] · [link](https://github.com/block/buzz)
- [[2026-07-23_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-07-23_radar_AstrBotDevsAstrBot|AstrBotDevs/AstrBot]] · [link](https://github.com/AstrBotDevs/AstrBot)

## Liên quan
- [[Radar — Môi trường Thực thi An toàn & Cô lập cho AI Agent]]
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]]
- [[Radar — Bảo mật và môi trường thực thi an toàn cho AI Agent]]
- [[Radar — Môi trường thực thi mã an toàn (Sandboxed Code Execution)]]
- [[Radar — Môi trường Sandbox & Bảo mật cho AI Agent]]