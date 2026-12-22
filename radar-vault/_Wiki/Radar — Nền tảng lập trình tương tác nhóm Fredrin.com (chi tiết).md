---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-21
---

# Nền tảng lập trình tương tác nhóm Fredrin.com — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nền tảng lập trình tương tác nhóm Fredrin.com]] · 1 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Dự án [[Radar — Nền tảng lập trình tương tác nhóm Fredrin.com|Fredrin.com]] giới thiệu mô hình "Multiplayer [[Radar — Nền tảng lập trình tương tác nhóm Fredrin.com|Software Factory]]", nơi các nhóm phát triển và các [[AI Agent]] cùng lập kế hoạch, viết mã và triển khai phần mềm trên một giao diện thống nhất.

Nền tảng cho phép người dùng tận dụng ngay các gói đăng ký Claude Code (Max) hoặc ChatGPT (Codex) sẵn có để vận hành các bot xử lý công việc theo ticket. Trình điều phối (Orchestrator) của Fredrin sẽ chia nhỏ cuộc trò chuyện thành các thẻ công việc và phân công cho các bot chuyên biệt (như Planner, Designer, Fixer). Đáng chú ý, nền tảng sẽ tự động nạp toàn bộ các thiết lập kỹ thuật (như quy trình TDD, code review, design system) nằm trong thư mục `.claude/skills` của repo vào mọi AI Worker.

---

## Nguồn (1)
- [[2026-12-21_radar_Show_HN_Fredrincom_The_Multipl|Show HN: Fredrin.com – The Multiplayer Software Factory]] · [link](https://www.fredrin.com) · 📅 Fri, 18 Dec 2026 08:48:20 +0000