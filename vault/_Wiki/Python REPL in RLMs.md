---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- Python REPL trong RLM
- RLM REPL Environment
summary: "Môi trường Python REPL trong RLMs cho phép mô hình ngôn ngữ suy luận bằng mã và các lời gọi đệ quy thông qua các hàm tích hợp sẵn."
---

# Python REPL in RLMs

Môi trường Python REPL trong [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] cho phép mô hình ngôn ngữ suy luận bằng mã và các lời gọi đệ quy thông qua các hàm tích hợp sẵn.

## Khởi tạo và Cơ chế Hoạt động

Trong một triển khai Python REPL in RLMs, ngữ cảnh được chuyển vào môi trường Python REPL dưới dạng biến trong bộ nhớ. Điều này cho phép LM suy luận bằng mã và các lời gọi LM đệ quy thay vì chỉ hoạt động trong không gian token thuần túy. 

Môi trường REPL cho [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]] được khởi tạo với một hàm `llm_query` cốt lõi, cho phép truy vấn một LLM có khả năng xử lý khoảng 500K ký tự. Ngoài ra, RLM với REPL (không có sub-calls) còn cho phép truy cập, biến đổi và phân tích ngữ cảnh một cách tương tác trực tiếp trong môi trường REPL.

## Các Hàm và Tác Vụ trong REPL

Môi trường này cung cấp các công cụ gọi hàm chuyên biệt để xử lý các độ phức tạp khác nhau của tác vụ:

- `llm_query(prompt)`: Được sử dụng cho các tác vụ con đơn giản như tóm tắt, trích xuất hoặc trả lời câu hỏi trực tiếp. Hàm này cũng có khả năng xử lý khoảng 500K ký tự.
- `rlm_query(context, query)`: Được sử dụng cho các tác vụ con phức tạp cần suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]], lặp lại bằng cách khởi tạo một vòng lặp `RLM_REPL` đầy đủ. Khi đạt đến độ sâu đệ quy tối đa (maximum recursion depth), `rlm_query` sẽ tự động chuyển về sử dụng `llm_query`.

## Tối ưu hóa Runtime và Giới hạn Kỹ thuật

Việc sử dụng hàm `llm_query` gây ra chi phí runtime cao. Do đó, để tối ưu hiệu suất, hệ thống cần batch thông tin khoảng $10\text{k}$ - $15\text{k}$ ký tự cho mỗi lần gọi `llm_query` trong khi vẫn phải tuân thủ giới hạn $32\text{k}$ token.

Trong quá trình thực thi, kết quả đầu ra từ môi trường REPL trong RLM bị cắt ngắn (truncated) để tránh làm tràn cửa sổ ngữ cảnh (context window). Cuối cùng, câu trả lời kết luận trong hệ thống RLM với REPL bắt buộc phải được cung cấp thông qua hàm `FINAL()` hoặc `FINAL_VAR()`.

## Liên quan
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]
- [[Thiết kế scaffold RLM (prompt là biến, đệ quy biểu tượng)]]