---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["OOLONG Benchmark", "OOLONG-Pairs Benchmark"]
summary: "OOLONG là benchmark suy luận dài yêu cầu dán nhãn ngữ nghĩa và tổng hợp nhãn với độ phức tạp tuyến tính hoặc bậc hai."
---

# OOLONG

*Type: Benchmark*  
*Summary: OOLONG là benchmark suy luận dài yêu cầu dán nhãn ngữ nghĩa và tổng hợp các nhãn với độ phức tạp tuyến tính hoặc bậc hai (đối với biến thể OOLONG-Pairs).*  
*Aliases: OOLONG Benchmark, OOLONG-Pairs, OOLONG-Pairs Benchmark.*

## Tổng quan và Độ phức tạp xử lý

OOLONG là benchmark suy luận dài yêu cầu dán nhãn ngữ nghĩa và tổng hợp các nhãn, trong đó độ phức tạp xử lý tỉ lệ tuyến tính với độ dài đầu vào. 

Bên cạnh đó, biến thể [[OOLONG-Pairs]] (hay OOLONG-Pairs Benchmark) đòi hỏi mô hình phải tổng hợp các cặp đoạn (pairs of chunks) để tạo câu trả lời cuối cùng, dẫn đến độ phức tạp xử lý tỉ lệ bình phương so với độ dài đầu vào. Cụ thể, OOLONG-Pairs Benchmark đảm bảo tỷ lệ mở rộng bậc hai (quadratic scaling), trong đó mô hình bắt buộc phải trả về tất cả các cặp thỏa mãn một số thuộc tính thay vì chỉ thực hiện thao tác đếm đơn thuần.

## Liên quan
- [[LongBench-v2 CodeQA]]
- [[LongBench (Benchmark)]]
- [[Độ phức tạp xử lý ngữ cảnh dài (S-NIAH, OOLONG, OOLONG-Pairs)]]