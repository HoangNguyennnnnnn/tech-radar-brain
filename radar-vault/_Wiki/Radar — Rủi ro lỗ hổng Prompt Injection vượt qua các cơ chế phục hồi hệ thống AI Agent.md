---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- Prompt Injection
- Agent Recovery
- Snapshot Restore
- AgentDojo
- Persistence Audit
- Security Vulnerability
updated: '2026-12-23'
status: draft
source_count: 1
---

# Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-23

## Vấn đề

- Các kỹ thuật khôi phục hệ thống hiện tại (xóa hội thoại, khôi phục snapshot, hoàn tác công cụ) không thể xóa sạch tác hại của các cuộc tấn công prompt injection biết trước cơ chế phục hồi (recovery-aware injection). · 🗓 2026-12-23
- Thao tác khôi phục Snapshot toàn bộ vẫn bỏ sót từ 24% đến 34% thiệt hại từ các đợt tấn công thành công do đòn tấn công nằm ở các hiệu ứng ẩn đặt lịch, vật mang tái nhiễm (re-infection carriers) hoặc trạng thái bên ngoài user. · 🗓 2026-12-23
- Các hành động hoàn tác dựa trên vết lịch sử (trace-based undo) phần lớn không thể đảo ngược hoặc không thể bù đắp được các thiệt hại nguy hiểm đã thực thi. · 🗓 2026-12-23

## Điểm chính

- Bộ dữ liệu AgentDojo mở rộng thêm 40 tác vụ tấn công prompt injection dạng recovery-aware kết hợp các công cụ lưu trữ trạng thái bền vững và tính năng tua thời gian.
- Tấn công recovery-aware giữ lại nhiều hơn từ 5 đến 13 điểm phần trăm thiệt hại so với các đòn tấn công thông thường dưới mọi chiến lược khôi phục.
- Đề xuất quy trình kiểm toán tính bền vững (Persistence Audit) giúp giảm thiệt hại dư thừa từ 47% xuống 38% bằng cách so sánh sự thay đổi trạng thái và cách ly vật mang tái nhiễm.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent (chi tiết)|Rủi ro lỗ hổng Prompt Injection vượt qua các cơ chế phục hồi hệ thống AI Agent — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Prompt_Injection_That_Survives|Prompt Injection That Survives Recovery in LLM Agents]] · [link](https://arxiv.org/abs/2612.31782) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Prompt injection và tấn công nhắm agent dùng tool]]