---
source_count: 7
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-09-06'
---

# Hệ điều hành và Khung điều phối AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hệ điều hành và Khung điều phối AI Agent]] · 7 nguồn · 🗓 2026-08-16

## Tổng hợp đầy đủ

- **Tầm nhìn [[Radar — Khung phát triển ứng dụng AI và Tự động hóa quy trình|Agent-Native]]**: [[Radar — Hệ điều hành và Khung điều phối AI Agent|CLI-Anything]] giải quyết khoảng cách giữa phần mềm hiện tại và [[AI Agent]] bằng cách tự động tạo CLI, cho phép các Agent như Cursor, Claude Code sử dụng phần mềm trực tiếp thông qua CLI-Hub.
- **Không gian làm việc hợp nhất**: holaOS và Omnigent cho phép chạy song song nhiều Agent (Claude Code, Codex, Pi) trong cùng một phiên làm việc, chia sẻ chung bộ nhớ cục bộ dưới dạng tệp phẳng (plain files) và đồng bộ hóa trên nhiều thiết bị (PC, trình duyệt, điện thoại).
- **Quản lý phiên bản và bộ nhớ chung**: Atlas hoạt động như một hệ thống kiểm soát nguồn (source control) dành riêng cho Agent, giúp theo dõi các thay đổi mã nguồn của từng Agent và đồng bộ hóa quyết định của Agent này vào gợi ý (prompt) của Agent khác.
- **Môi trường thực thi an toàn**: Centaur cung cấp môi trường sandbox Kubernetes cô lập cho các cuộc hội thoại của Agent qua Slack, hỗ trợ lưu trữ trạng thái có thể phát lại (replayable state). OpenHands Agent Canvas đóng vai trò là trung tâm điều khiển tự lưu trữ (self-hosted) để tự động hóa các tác vụ hàng ngày.
- **Ứng dụng giáo dục**: OpenMAIC (v0.3.2) nâng cấp trải nghiệm lớp học đa Agent với khả năng xuất video MP4 một cú nhấp chuột, chỉnh sửa slide bằng AI thông qua JSON Patch, và tích hợp các nhà cung cấp mô hình lớn như Azure OpenAI, Amazon Bedrock, và Claude.

## Nguồn (7)
- [[2026-08-16_radar_THU-MAICOpenMAIC|THU-MAIC/OpenMAIC]] · [link](https://github.com/THU-MAIC/OpenMAIC)
- [[2026-08-16_radar_HKUDSCLI-Anything|HKUDS/CLI-Anything]] · [link](https://github.com/HKUDS/CLI-Anything)
- [[2026-08-15_radar_pacifioatlas|pacifio/atlas]] · [link](https://github.com/pacifio/atlas)
- [[2026-08-15_radar_OpenHandsOpenHands|OpenHands/OpenHands]] · [link](https://github.com/OpenHands/OpenHands)
- [[2026-08-13_radar_paradigmxyzcentaur|paradigmxyz/centaur]] · [link](https://github.com/paradigmxyz/centaur)
- [[2026-08-13_radar_omnigent-aiomnigent|omnigent-ai/omnigent]] · [link](https://github.com/omnigent-ai/omnigent)
- [[2026-08-13_radar_holaboss-aiholaOS|holaboss-ai/holaOS]] · [link](https://github.com/holaboss-ai/holaOS)

## Liên quan
- [[Radar — AI và Tương tác Người dùng-Giao diện]]
- [[Radar — AI và Tự động hóa Trình duyệt-Tương tác Web]]
- [[Radar — Khung phát triển & Hệ điều hành cho AI Agent]]