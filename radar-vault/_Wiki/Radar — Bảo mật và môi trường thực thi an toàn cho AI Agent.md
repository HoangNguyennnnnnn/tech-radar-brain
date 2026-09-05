---
aliases:
- NVIDIA
- OpenShell
- SkillSpector
- AI Agent Security
- Sandbox
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-09-04'
---

# Bảo mật và môi trường thực thi an toàn cho AI Agent

> ⚠️ Vấn đề · 2 nguồn · 🗓 🆕 Mới 2026-09-03

## Điểm chính

- Nghiên cứu thực tế chỉ ra 26.1% kỹ năng (skills) của AI agent chứa lỗ hổng bảo mật và 5.2% có dấu hiệu độc hại.
- NVIDIA ra mắt OpenShell, một runtime an toàn và riêng tư sử dụng các hộp cát (sandboxed environments) để cô lập hoạt động của agent tự trị.
- NVIDIA giới thiệu [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent|SkillSpector]], công cụ quét tĩnh giúp phát hiện [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]], rò rỉ dữ liệu và prompt injection trong các kỹ năng của agent trước khi cài đặt.
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent|SkillSpector]] là một phần của đường ống kiểm duyệt "NVIDIA Verified Skills" nhằm đánh giá và ký xác nhận an toàn cho các kỹ năng trước khi đưa lên catalog.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật và môi trường thực thi an toàn cho AI Agent (chi tiết)|Bảo mật và môi trường thực thi an toàn cho AI Agent — chi tiết]]

## Nguồn (2)
- [[2026-09-03_radar_NVIDIAOpenShell|NVIDIA/OpenShell]] · [link](https://github.com/NVIDIA/OpenShell)
- [[2026-09-03_radar_NVIDIASkillSpector|NVIDIA/SkillSpector]] · [link](https://github.com/NVIDIA/SkillSpector)

## Liên quan
- [[Radar — Hạ tầng, Bảo mật và Quản lý AI Agent]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn]]
- [[Radar — Bảo mật, Rủi ro và Quản trị Tác nhân AI (AI Agents)]]
- [[Radar — Môi trường thực thi & Tích hợp AI Agent an toàn (chi tiết)]]