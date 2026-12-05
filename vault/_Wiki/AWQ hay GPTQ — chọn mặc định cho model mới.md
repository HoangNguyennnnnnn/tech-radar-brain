---
type: note
summary: 'Ghi chú quyết định: chọn AWQ làm mặc định khi triển khai model mới; GPTQ
  khi kiểm soát được phân bố calibration và tối ưu cho một miền.'
aliases:
- AWQ vs GPTQ
tags:
- type/note
sources:
- 2026-09-20_arxiv_230600978_AWQ_Activation-aware_Weight_Qu
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-12-06'
status: review
source_count: 2
---

# AWQ hay GPTQ — chọn mặc định cho model mới

> Ghi chú QUYẾT ĐỊNH của chủ nhân vault (không phải nội dung từ paper). Cơ sở kỹ thuật + số liệu: [[AWQ (Activation-aware Weight Quantization)]] và [[GPTQ]].

**Mặc định chọn: [[AWQ (Activation-aware Weight Quantization)|AWQ]].**

## Vì sao AWQ an toàn hơn làm mặc định

- Tập calibration nhỏ.
- Dữ liệu thực tế khác phân bố calibration.
- Model là instruction-tuned.
- Model làm coding, toán hoặc [[Multimodal AI|multimodal]].
- Muốn giữ khả năng tổng quát thay vì chỉ tối ưu perplexity trên một tập văn bản.

## Khi nào [[GPTQ]] vẫn là lựa chọn tốt

- Calibration data đại diện tốt cho dữ liệu triển khai.
- Chỉ quan tâm một miền cụ thể.
- Muốn tối ưu reconstruction/perplexity trên miền đó.
- Đang dùng pipeline hoặc kernel GPTQ đã ổn định.
- Cần thử nhiều cấu hình low-bit, đặc biệt 3-bit.

## Không phải chọn một: AWQ + GPTQ kết hợp được

Paper AWQ nói rõ hai phương pháp **trực giao** (orthogonal) — AWQ bảo vệ kênh trọng số nổi bật bằng co giãn theo activation, GPTQ bù sai số theo thông tin bậc hai — nên ghép được, và chỗ ghép có giá trị nhất là **bit cực thấp**. Số đo từ nguồn (Table 9, WikiText-2 PPL, **INT2-g64**, [AWQ paper](https://arxiv.org/abs/2306.00978)):

| OPT | 1.3B | 2.7B | 6.7B | 13B | 30B |
|---|---|---|---|---|---|
| FP16 | 14,62 | 12,47 | 10,86 | 10,13 | 9,56 |
| RTN | 10476 | 193210 | 7622 | 17564 | 8170 |
| GPTQ | 46,67 | 28,15 | 16,65 | 16,74 | 11,75 |
| **AWQ + GPTQ** | **35,71** | **25,70** | **15,71** | **13,25** | **11,38** |

Tức ở INT2, ghép AWQ vào trước GPTQ kéo PPL của OPT-6.7B từ 16,65 xuống 15,71 và OPT-13B từ 16,74 xuống 13,25 — cải thiện rõ nhất ở mô hình nhỏ/trung, nơi lượng tử hoá 2-bit đau nhất.

> *(Suy luận, nguồn KHÔNG mô tả quy trình ghép)*: thứ tự hợp lý là chạy AWQ trước để tìm hệ số co giãn $s$ theo thống kê activation, rồi để GPTQ lượng tử hoá trên nền trọng số đã co giãn — vì AWQ chỉ là biến đổi tương đương trước lượng tử hoá, còn GPTQ cần Hessian của trọng số sắp bị lượng tử.

## Chốt

AWQ tốt hơn như lựa chọn **triển khai tổng quát**. GPTQ tốt hơn khi **kiểm soát được phân bố calibration** và muốn tối ưu sâu cho một miền cụ thể. Ở mức bit cực thấp thì **dùng cả hai** (bảng trên), không phải chọn một.

## Liên quan
- [[AWQ (Activation-aware Weight Quantization) — Bảng số liệu (nguồn)]]
- [[GPTQ — Bảng số liệu (nguồn)]]
- [[Optimal Brain Quantization (OBQ)]] — nền thông tin bậc hai mà GPTQ mở rộng
- [[Post-Training Quantization]] — họ phương pháp chứa cả hai
- [[Nén mô hình ngôn ngữ lớn]] — bức tranh chung
- [[Qwen3-4B-Instruct-2507]]