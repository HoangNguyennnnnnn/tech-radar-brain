---
aliases:
- DuetHarness
- Policy-Harness Co-Optimization
- Nash Equilibrium
- Qwen3.5-9B
- AppWorld
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-22'
---

# Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- DuetHarness đề xuất cơ chế tối ưu hóa hai chiều đồng thời cho cả chính sách (policy) của Agent và môi trường thực thi ([[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]]).
- Biến sự tương tác giữa Agent và [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|Harness]] thành bài toán trò chơi trả thưởng chung (common-payoff game), hướng tới điểm cân bằng Nash (Nash equilibrium).
- Quy trình luân phiên: khi đóng băng policy, trình biên tập học cách sửa harness từ phản hồi chạy thử; khi đóng băng harness, policy tự thích ứng bằng cách huấn luyện với các phiên bản [[Radar — Agent tự cải thiện — tiến hoá harness và thiết kế agent tự động|harness]].
- Thử nghiệm với Qwen3.5-9B trên 3 bộ tiêu chuẩn Agent cho thấy DuetHarness liên tục đánh bại các mô hình agent truyền thống và các baseline mạnh.
- Phân tích triệt tiêu (Ablation) chứng minh hiệu quả đến từ việc tối ưu hóa luân phiên hai chiều chứ không chỉ đơn thuần là tinh chỉnh hai bên độc lập.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy (chi tiết)|Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_DuetHarness_Bidirectional_Poli|DuetHarness: Bidirectional Policy-Harness Co-Optimization for LLM Agents]] · [link](https://arxiv.org/abs/2612.30014) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung DuoGate kiểm soát hành động và ngữ cảnh cho AI Agent]]