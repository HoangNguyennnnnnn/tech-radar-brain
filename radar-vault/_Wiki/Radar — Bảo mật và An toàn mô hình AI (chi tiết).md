---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-23
---

# Bảo mật và An toàn mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bảo mật và An toàn mô hình AI]] · 5 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Các nghiên cứu tập trung vào việc tăng cường tính an toàn cho mô hình tại thời điểm suy luận (inference-time). Thay vì chỉ dựa vào các bộ lọc bề mặt, các giải pháp mới như AUIC hay Late-Gate can thiệp sâu vào cấu trúc chú ý hoặc quy trình xử lý truy vấn của mô hình. Đặc biệt, vấn đề kiểm chứng phần cứng (GPU) được giải quyết bằng cách sử dụng các phép biến đổi toán học không làm thay đổi kết quả trên phần cứng tốt, từ đó cô lập các thiết bị bị lỗi ([[Radar — Bảo mật và An toàn mô hình AI|Silent Data Corruption]]) mà không cần dựa vào các ngưỡng sai số lỏng lẻo.

## Nguồn (5)
- [[2026-12-23_radar_Towards_Safer_Large_Vision_Lan|Towards Safer Large Vision Language Models via Agentic Unsafe Intent Clarification]] · [link](https://arxiv.org/abs/2612.33002) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_See_but_Dont_Say_Layer-Asymmet|See but Don't Say: Layer-Asymmetric Attention Gating for LLM Safety Editing]] · [link](https://arxiv.org/abs/2612.32019) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_SURE_data-efficient_safety_gua|SURE: data-efficient safety guardrailing via internal representations and uncertainty-weighted pseudo-labels]] · [link](https://arxiv.org/abs/2612.31640) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_TIVI_Internalizing_Visual_Insp|TIVI: Internalizing Visual Inspection through Tool-Guided Exploration for AI-Generated Image Detection]] · [link](https://arxiv.org/abs/2612.31972) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Same_Answer_Different_Path_Tol|Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators]] · [link](https://arxiv.org/abs/2612.32694) · 📅 Tue, 22 Dec 2026 00:00:00 -0500