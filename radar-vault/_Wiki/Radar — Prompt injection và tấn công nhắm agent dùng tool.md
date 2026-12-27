---
type: note
aliases:
- prompt injection
- agent dùng tool
- VLM
- guardrail
- on-device agent
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-27'
---

# Prompt injection và tấn công nhắm agent dùng tool

> ⚠️ Vấn đề · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Vấn đề

- [[Radar — An ninh mạng AI, Đội ngũ SOC và Nghiên cứu Mẫu Prompt Jailbreak|Prompt injection]] gián tiếp vẫn lọt vào agent qua kênh mới: lịch sử hội thoại lành tính bị kẻ quan sát lợi dụng [[2026-11-27_radar_ContextLure_Exploiting_Benign_|nguồn]], ảnh nhiễu đối kháng ép VLM gọi tool độc [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|nguồn]], agent trên thiết bị bị chính tiền lệ đúng kéo vào vi phạm [[2026-11-24_radar_Correct_Precedents_Induce_Poli|nguồn]]. · 🗓 2026-12-03
- Bộ lọc làm sạch đầu vào bỏ sót biến thể chưa thấy: 81 kiểu chỉnh sửa lập trình vẫn qua mặt các decision model Laya [[2026-11-27_radar_Antares-Smaug_Adversarial_Name|nguồn]]. · 🗓 2026-12-03
- [[Radar — Bảo mật & Kiểm soát AI Agent|Guardrail]] kẹt giữa hai [[Radar — Quản trị và an toàn AI|rủi ro]]: từ chối cứng làm người dùng thật bế tắc, còn giải thích lý do từ chối lại chỉ đường cho kẻ tấn công [[2026-11-28_radar_FORK_Co-Evolving_Safe_Disclosu|nguồn]]. · 🗓 2026-12-03

## Điểm chính

- Kênh tấn công mới nhắm agent: lịch sử hội thoại [[2026-11-27_radar_ContextLure_Exploiting_Benign_|nguồn]], ảnh đối kháng lên VLM [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|nguồn]], tiền lệ quyết định của agent trên thiết bị [[2026-11-24_radar_Correct_Precedents_Induce_Poli|nguồn]], hội thoại thích ứng nhiều lượt ([[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể|TACT]]-Bench) [[2026-11-27_radar_TACT-Bench_Testing_Adaptive_Co|nguồn]].
- Phòng thủ đề xuất: kiến trúc 3 LLM cách ly dữ liệu không tin cậy (Trident) [[2026-12-01_radar_Trident_A_Tri-LLM_Architecture|nguồn]], phát hiện không cần huấn luyện bằng thông tin tương hỗ trong RAG (MINE) [[2026-11-28_radar_MINE_A_Training-Free_Defense_a|nguồn]], xoá giá trị bất thường kèm kiểm phản hồi (AVERT) [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|nguồn]].
- Bộ lọc dựa trên mẫu đã thấy không khái quát được (Antares-Smaug) [[2026-11-27_radar_Antares-Smaug_Adversarial_Name|nguồn]].
- Chính lời từ chối cũng là bề mặt tấn công — FORK đồng tiến hoá cách giải thích an toàn [[2026-11-28_radar_FORK_Co-Evolving_Safe_Disclosu|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Prompt injection và tấn công nhắm agent dùng tool (chi tiết)|Prompt injection và tấn công nhắm agent dùng tool — chi tiết]]

## Nguồn (8)
- [[2026-12-01_radar_Trident_A_Tri-LLM_Architecture|Trident: A Tri-LLM Architecture for Securing Dynamic Agentic AI Systems]] · [link](https://arxiv.org/abs/2611.35150) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_MINE_A_Training-Free_Defense_a|MINE: A Training-Free Defense against Indirect Prompt Injection via Mutual Information and Embedding Variance]] · [link](https://arxiv.org/abs/2611.34188) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_FORK_Co-Evolving_Safe_Disclosu|FORK: Co-Evolving Safe Disclosure and Decision Skills Against Attackers Who Read Every Refusal]] · [link](https://arxiv.org/abs/2611.33879) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_TACT-Bench_Testing_Adaptive_Co|TACT-Bench: Testing Adaptive Conversational Threats against Tool-Use Agents]] · [link](https://arxiv.org/abs/2611.31756) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ContextLure_Exploiting_Benign_|ContextLure: Exploiting Benign Conversation History for Indirect Prompt Injection]] · [link](https://arxiv.org/abs/2611.31424) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Antares-Smaug_Adversarial_Name|Antares-Smaug: Adversarial Names, Tokens and Attack Rewrites: Sanitisers Miss Unseen Generalisations]] · [link](https://arxiv.org/abs/2611.31347) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection]] · [link](https://arxiv.org/abs/2611.33532) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Correct_Precedents_Induce_Poli|Correct Precedents Induce Policy Violations in On-Device LLM Agents]] · [link](https://arxiv.org/abs/2611.27216) · 📅 Mon, 23 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả]]
- [[Radar — Bảo mật và Kiểm soát AI Agent]]
- [[Radar — Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent]]