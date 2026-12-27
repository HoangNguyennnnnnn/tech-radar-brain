---
aliases:
- T3MP3ST
- NebulaGuard
- OOD Detection
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-19'
---

# AI Safety, Security & Guardrails

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-19

## Vấn đề

- Các tác nhân AI (Agent) có thể bị tấn công bởi các đầu vào đối kháng (adversarial inputs) hoặc các hướng dẫn độc hại, gây [[Radar — Quản trị và an toàn AI|rủi ro]] vật lý. · 🗓 2026-12-19
- Các hệ thống guardrail hiện tại thường chỉ dừng ở mức phiên (session-level) và chưa đủ khả năng xử lý các rủi ro hành động (action-risk) theo thời gian thực. · 🗓 2026-12-19
- Việc phát hiện các mối đe dọa mới yêu cầu dữ liệu gán nhãn, gây chậm trễ trong triển khai. · 🗓 2026-12-19

## Điểm chính

- T3MP3ST cung cấp nền tảng [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|tấn công tự động]] (red teaming) cho các tác nhân AI.
- NebulaGuard là hệ thống guardrail hợp nhất cho các tác nhân [[Radar — Công cụ và Framework phát triển AI|GUI]] di động, kiểm soát cả nội dung và [[Radar — Quản trị và an toàn AI|rủi ro]] hành động.
- Phương pháp phát hiện OOD ([[Radar — Phương pháp DiffPrompt thích ứng liên tục tại thời điểm kiểm tra (Continual TTA)|Out-of-distribution]]) mới cho phép phát hiện tấn công mà không cần huấn luyện lại [[Radar — Phương pháp phân loại chế độ hỏng hóc hiếm bằng sự đồng thuận giữa Classifier|classifier]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — AI Safety, Security & Guardrails (chi tiết)|AI Safety, Security & Guardrails — chi tiết]]

## Nguồn (3)
- [[2026-12-19_radar_elder-pliniusT3MP3ST|elder-plinius/T3MP3ST]] · [link](https://github.com/elder-plinius/T3MP3ST)
- [[2026-12-19_radar_One_Space_Dynamically_Many_Det|One Space, Dynamically Many Detectors: OOD and Few-Shot Detection of Adversarial Inputs to VLA Policies, Toward Self-Evolving Robot Defenses]] · [link](https://arxiv.org/abs/2612.28459) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_NebulaGuard_A_Unified_Content-|NebulaGuard: A Unified Content-Safety and Action-Risk Guardrail for Mobile GUI Agents]] · [link](https://arxiv.org/abs/2612.27884) · 📅 Fri, 18 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Cổng an toàn thị giác hai giai đoạn cho AI Agent điều khiển máy tính]]
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ]]