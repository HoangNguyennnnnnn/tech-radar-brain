---
type: note
summary: "Ghi chú quyết định: chọn AWQ làm mặc định khi triển khai model mới; GPTQ khi kiểm soát được phân bố calibration và tối ưu cho một miền."
tags:
- type/note
sources: []
updated: '2026-09-20'
status: review
source_count: 0
aliases:
- AWQ vs GPTQ
---

# AWQ hay GPTQ — chọn mặc định cho model mới

> Ghi chú QUYẾT ĐỊNH của chủ nhân vault (không phải nội dung từ paper). Cơ sở kỹ thuật + số liệu: [[AWQ (Activation-aware Weight Quantization)]] và [[GPTQ]].

**Mặc định chọn: [[AWQ (Activation-aware Weight Quantization)|AWQ]].**

## Vì sao AWQ an toàn hơn làm mặc định

- Tập calibration nhỏ.
- Dữ liệu thực tế khác phân bố calibration.
- Model là instruction-tuned.
- Model làm coding, toán hoặc multimodal.
- Muốn giữ khả năng tổng quát thay vì chỉ tối ưu perplexity trên một tập văn bản.

## Khi nào [[GPTQ]] vẫn là lựa chọn tốt

- Calibration data đại diện tốt cho dữ liệu triển khai.
- Chỉ quan tâm một miền cụ thể.
- Muốn tối ưu reconstruction/perplexity trên miền đó.
- Đang dùng pipeline hoặc kernel GPTQ đã ổn định.
- Cần thử nhiều cấu hình low-bit, đặc biệt 3-bit.

## Chốt

AWQ tốt hơn như lựa chọn **triển khai tổng quát**. GPTQ tốt hơn khi **kiểm soát được phân bố calibration** và muốn tối ưu sâu cho một miền cụ thể. Ở mức bit cực thấp, hai cái không loại trừ nhau — có thể kết hợp (xem mục "trực giao với GPTQ" ở trang AWQ).

## Liên quan
- [[Post-Training Quantization]] — họ phương pháp chứa cả hai
- [[Nén mô hình ngôn ngữ lớn]] — bức tranh chung