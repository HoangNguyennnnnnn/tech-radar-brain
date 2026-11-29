---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-11-29'
---

# Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent AI tự động hóa máy tính, thiết bị di động và công việc chuyên môn]] · 5 nguồn · 🗓 2026-11-28

## Tổng hợp đầy đủ

Khả năng tự động hóa tác vụ end-to-end của [[AI Agent]] được mở rộng sang cả hệ điều hành máy tính, thiết bị di động và môi trường nhà thông minh. Đối với thiết bị di động, Phone Harness (Bài 3) hỗ trợ các agent như Claude Code hay Codex cuộn, chạm, nhập dữ liệu trên điện thoại iPhone (qua macOS iPhone Mirroring) hoặc Android (qua ADB) mà không cần can thiệp hệ thống. Ở cấp độ máy tính cá nhân, agent-desktop của Vercel Labs (Bài 19) sử dụng cây truy cập (Accessibility Tree) của macOS/Windows/Linux để đọc và điều khiển phần mềm dạng cấu trúc JSON mà không cần khớp điểm ảnh (pixel matching).

Trong lĩnh vực bán hàng, Harvey (Bài 47) là [[AI Agent]] kinh doanh tự hoạt động, thực hiện việc tìm kiếm khách hàng tiềm năng, soạn thảo email cá nhân hóa và quản lý phản hồi nhằm đặt lịch hẹn. Điểm đặc biệt của Harvey là chạy trực tiếp thông qua tài khoản Claude Pro/Max hoặc ChatGPT Codex sẵn có mà không phát sinh chi phí API.

Trong nghiên cứu khoa học, Google Cloud AI Research giới thiệu PaperOrchestra (Bài 11), khung multi-agent giúp tổng hợp ý tưởng và nhật ký thực nghiệm thành bài báo khoa học chuẩn LaTeX đầy đủ biểu đồ và tổng quan tài liệu. Cuối cùng, hệ sinh thái HA-MCP (Bài 54) kết nối các trợ lý AI thông qua giao thức MCP để điều khiển thiết bị, truy vấn trạng thái và quản lý kịch bản tự động hóa trong Home Assistant.

---

## Nguồn (5)
- [[2026-11-21_radar_phone-harnessphone-harness|phone-harness/phone-harness]] · [link](https://github.com/phone-harness/phone-harness)
- [[2026-11-21_radar_google-researchpaper-orchestra|google-research/paper-orchestra]] · [link](https://github.com/google-research/paper-orchestra)
- [[2026-11-04_radar_vercel-labsagent-desktop|vercel-labs/agent-desktop]] · [link](https://github.com/vercel-labs/agent-desktop)
- [[2026-11-01_radar_ethanplusaiharvey|ethanplusai/harvey]] · [link](https://github.com/ethanplusai/harvey)
- [[2026-10-28_radar_homeassistant-aiha-mcp|homeassistant-ai/ha-mcp]] · [link](https://github.com/homeassistant-ai/ha-mcp)

## Liên quan
- [[Radar — Tự Động Hóa Thiết Bị & Giao Diện Người Dùng Bằng AI Agent]]