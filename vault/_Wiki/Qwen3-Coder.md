---
type: concept
tags:
- type/concept
sources:
- 2026-11-30_arxiv_251224601_Recursive_Language_Models
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["RLM(Qwen3-Coder)", "Qwen3-Coder-480B-A35B"]
summary: "Qwen3-Coder là dòng mô hình mã hóa trong hệ thống RLM, nổi bật với quỹ đạo lỗi cú pháp, chiến lược gọi sub-LM và chi phí runtime."
---

# Qwen3-Coder

Dòng mô hình mã hóa Qwen3-Coder được đánh giá trong hệ thống [[Recursive Language Models (RLM)|Recursive Language Models (RLMs)]], nổi bật với các đặc tính về quỹ đạo lỗi cú pháp, chiến lược gọi sub-LM, và chi phí runtime trên các tác vụ như [[BrowseComp-Plus]] và [[OOLONG]].

## Hiệu suất và Quỹ đạo Lỗi trong Đệ quy

Các quỹ đạo của RLM(Qwen3-Coder) chứa nhiều lỗi cú pháp hơn đáng kể so với [[GPT-5]]. Do đó, độ sâu đệ quy cao hơn đối với RLM(Qwen3-Coder) cho kết quả kém hơn trung bình do các lỗi cú pháp này lan truyền sang các lệnh gọi sub-call.

Trong tác vụ [[OOLONG]], Qwen3-Coder sử dụng một số lượng lớn sub-calls (trung bình 500) cho các rollout chính xác, nhiều hơn đáng kể so với [[GPT-5]].

## Đặc điểm Kiến trúc và Chiến lược Gọi Sub-LM

Đối với biến thể **Qwen3-Coder-480B-A35B**, mô hình có xu hướng xuất ra nhiều khối mã trong một bước duy nhất thay vì theo kiểu lặp đi lặp lại như [[GPT-5]]. 

Bên cạnh đó, Qwen3-Coder-480B-A35B khuyến nghị gom nhóm thông tin vào mỗi lần gọi `llm_query` với mục tiêu khoảng ~200k ký tự để giảm thiểu chi phí runtime. Ngược lại, hàm do Qwen3-Coder định nghĩa để phân loại các mục theo ngữ nghĩa lại sử dụng một sub-LM call cho mỗi dòng, dẫn đến hàng nghìn recursive sub-call khi áp dụng cho toàn bộ ngữ cảnh đầu vào.

## So sánh Chi phí và Tác vụ

Trên tác vụ [[BrowseComp-Plus]], summary agent sử dụng Qwen3-Coder đắt hơn trung bình gần $15\times$ so với [[GPT-5]].

## Liên quan
- [[Recursive Language Models (RLM) — Bảng số liệu (nguồn)]]
- [[Qwen3-4B-Instruct-2507]]