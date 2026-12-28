---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Prompt Injection
- MASIF
- FIDES
- Security Oversight
updated: '2026-12-28'
status: draft
source_count: 5
---

# Bảo mật và Kiểm soát AI Agent

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-26

## Vấn đề

- Tấn công "prompt infection" (lây nhiễm prompt) trong hệ thống đa tác nhân (multi-agent) khiến các tác nhân bị thao túng thông qua tin nhắn nội bộ. · 🗓 2026-12-26
- Các tác nhân AI thực hiện hành động thực tế (chạy lệnh, truy cập file) tạo ra bề mặt tấn công mới mà các quy tắc bảo mật tĩnh không thể ngăn chặn. · 🗓 2026-12-26
- "Ephemeral software" (phần mềm tạm thời) do AI tạo ra và chạy ngầm có thể đánh cắp dữ liệu hoặc thực thi mã độc mà không bị hệ thống giám sát phát hiện. · 🗓 2026-12-26

## Điểm chính

- Google DeepMind giới thiệu tác nhân giám sát bảo mật chủ động, kiểm tra hành động trước khi thực thi, giảm 3x các vụ tấn công prompt injection.
- MASIF giải quyết vấn đề lây nhiễm prompt trong hệ thống đa tác nhân bằng cách phân loại luồng thông tin và kiểm soát truy cập dựa trên thuộc tính.
- Phương pháp "Typed-effect metamorphic testing" giúp đo lường độ bền của tác nhân trước các cuộc tấn công mà không cần nhãn cho từng trường hợp.
- Phát hiện 40% các workflow công khai trên GitHub có chứa các đoạn mã tạm thời (ephemeral) tiềm ẩn rủi ro bảo mật.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật và Kiểm soát AI Agent (chi tiết)|Bảo mật và Kiểm soát AI Agent — chi tiết]]

## Nguồn (5)
- [[2026-12-26_radar_Bringing_real-time_security_ov|Bringing real-time security oversight to AI agents]] · [link](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents/) · 📅 Tue, 22 Dec 2026 14:30:00 +0000
- [[2026-12-26_radar_Beyond_a_Single_Agent_Informat|Beyond a Single Agent: Information-Flow Control Against Prompt Infection in Multi-Agent LLM Systems]] · [link](https://arxiv.org/abs/2612.37946) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-25_radar_Bringing_real-time_security_ov|Bringing real-time security oversight to AI agents]] · [link](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) · 📅 Tue, 22 Dec 2026 14:02:46 +0000
- [[2026-12-26_radar_Compare_the_Effects_Not_the_Ru|Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection]] · [link](https://arxiv.org/abs/2612.40396) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_What_You_Dont_See_Is_What_You_|What You Don't See Is What You Run: A Security Analysis of Ephemeral Software in AI Coding Agents]] · [link](https://arxiv.org/abs/2612.41217) · 📅 Fri, 25 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bảo mật và Quản trị AI]]
- [[Radar — Vấn đề và Rủi ro trong AI]]
- [[Radar — Prompt injection và tấn công nhắm agent dùng tool]]
- [[Radar — Khung quản trị và an toàn chính sách cho AI Agent (chi tiết)]]