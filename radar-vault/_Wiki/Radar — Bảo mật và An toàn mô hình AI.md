---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- LVLM
- Late-Gate
- SURE
- TIVI
- Silent Data Corruption
updated: '2026-12-26'
status: draft
source_count: 5
---

# Bảo mật và An toàn mô hình AI

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2026-12-23

## Vấn đề

- Rủi ro từ các nội dung độc hại tiềm ẩn trong mô hình đa phương thức (LVLM) do sự tương tác giữa các phương thức (text/image). · 🗓 2026-12-23
- Hiện tượng "rò rỉ" nội dung độc hại sau khi mô hình đã bắt đầu phản hồi an toàn do cơ chế căn chỉnh (alignment) chưa đủ sâu. · 🗓 2026-12-23
- Sự cố hỏng hóc dữ liệu âm thầm (Silent Data Corruption) trên các bộ tăng tốc AI (GPU) mà các bài kiểm tra truyền thống không phát hiện được. · 🗓 2026-12-23

## Điểm chính

- AUIC (1) sử dụng cơ chế đại lý (agentic) để viết lại truy vấn và truy xuất kiến thức an toàn nhằm ngăn chặn ý định độc hại.
- Late-Gate (2) áp dụng cơ chế cổng chú ý bất đối xứng để ngăn chặn mô hình phát ra nội dung độc hại trong quá trình tạo văn bản.
- SURE (3) huấn luyện bộ phân loại nhẹ trên trạng thái ẩn của LLM để phát hiện đầu vào độc hại mà không làm giảm hiệu năng chung.
- TIVI (14) huấn luyện VLM tự kiểm tra hình ảnh thông qua các công cụ hỗ trợ, giúp tăng độ chính xác trong việc phát hiện ảnh AI.
- Các bộ kiểm tra (oracle) dựa trên biến đổi chính xác (57) giúp phát hiện lỗi phần cứng GPU hiệu quả hơn so với các phương pháp kiểm tra truyền thống.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Bảo mật và An toàn mô hình AI (chi tiết)|Bảo mật và An toàn mô hình AI — chi tiết]]

## Nguồn (5)
- [[2026-12-23_radar_Towards_Safer_Large_Vision_Lan|Towards Safer Large Vision Language Models via Agentic Unsafe Intent Clarification]] · [link](https://arxiv.org/abs/2612.33002) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_See_but_Dont_Say_Layer-Asymmet|See but Don't Say: Layer-Asymmetric Attention Gating for LLM Safety Editing]] · [link](https://arxiv.org/abs/2612.32019) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_SURE_data-efficient_safety_gua|SURE: data-efficient safety guardrailing via internal representations and uncertainty-weighted pseudo-labels]] · [link](https://arxiv.org/abs/2612.31640) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_TIVI_Internalizing_Visual_Insp|TIVI: Internalizing Visual Inspection through Tool-Guided Exploration for AI-Generated Image Detection]] · [link](https://arxiv.org/abs/2612.31972) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Same_Answer_Different_Path_Tol|Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators]] · [link](https://arxiv.org/abs/2612.32694) · 📅 Tue, 22 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — An toàn và Bảo mật mô hình AI]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — An toàn, Bảo mật và Quản trị trong Ứng dụng Mô hình Ngôn ngữ]]
- [[Radar — Kiểm chứng, Bảo mật và Quản trị AI]]