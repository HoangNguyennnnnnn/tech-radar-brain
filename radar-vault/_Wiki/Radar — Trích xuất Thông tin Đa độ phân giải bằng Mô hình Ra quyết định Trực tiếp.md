---
aliases:
- LingDT-Decision-Extract
- Direct Decision Models
- Token-level Prediction
- Information Extraction
- SDPT
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-18
---

# Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-18

## Điểm chính

- LingDT-Decision-Extract mở rộng cơ chế khớp ứng viên (candidate matching) sang dự đoán phạm vi token trực tiếp trong văn bản nguồn.
- Đề xuất hai dạng đầu ra ra quyết định: cạnh tranh (mỗi token thuộc tối đa 1 mục tiêu) và không cạnh tranh (cho phép các nhãn đè đè lên nhau).
- Phương pháp Structured Decision Post-Training (SDPT) giúp tối ưu hóa dự đoán trích xuất thông qua học có hướng dẫn bởi phần thưởng.
- Kiến trúc UniDecision cải thiện đến 3.27 điểm [[Radar — Hệ thống cộng tác đa Agent và Không gian làm việc tích hợp AI|Macro]]-F1 trung bình khi kết hợp giám sát ở cả cấp độ chuỗi và cấp độ token.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp (chi tiết)|Trích xuất Thông tin Đa độ phân giải bằng Mô hình Ra quyết định Trực tiếp — chi tiết]]

## Nguồn (1)
- [[2026-12-18_radar_LingDT-Decision-Extract_Unifie|LingDT-Decision-Extract: Unified Multi-granularity Learning for Direct Decision Models]] · [link](https://arxiv.org/abs/2612.26357) · 📅 Thu, 17 Dec 2026 00:00:00 -0500