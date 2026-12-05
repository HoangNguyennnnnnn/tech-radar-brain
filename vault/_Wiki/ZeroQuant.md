---
type: concept
tags:
- type/concept
sources:
- 2026-09-19_arxiv_221017323_GPTQ_Accurate_Post-Training_Qu
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["ZeroQuant (EN)", "ZeroQuant (VI)"]
summary: "ZeroQuant là phương pháp chỉ áp dụng được tới mô hình 1.3 tỷ tham số và tiêu tốn khoảng 3 giờ tính toán."
---

# ZeroQuant

ZeroQuant là một thực thể chỉ có thể áp dụng tới mô hình 1.3 tỷ tham số và mất khoảng 3 giờ tính toán.

## Tổng quan

**ZeroQuant** là một thực thể được ghi nhận kèm theo các ràng buộc cụ thể về kích thước mô hình có thể áp dụng cũng như chi phí thời gian để thực hiện quá trình tính toán.

## Giới hạn Quy mô và Chi phí Tính toán

Trong phạm vi thông tin được cung cấp, ZeroQuant thể hiện hai thông số giới hạn cốt lõi trong quá trình áp dụng:

- **Quy mô mô hình tối đa:** ZeroQuant chỉ có thể áp dụng tới mô hình có kích thước **1.3 tỷ tham số**.
- **Thời gian tính toán:** Quá trình xử lý đối với ZeroQuant mất **khoảng 3 giờ tính toán**.

## Liên kết liên quan

- [[GPTQ]]
- [[Post-Training Quantization|Post-training quantization]]