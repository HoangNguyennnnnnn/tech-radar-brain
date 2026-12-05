---
type: concept
tags:
- type/concept
sources:
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["SCM", "Bộ nhớ tự kiểm soát"]
summary: "Self-Controlled Memory là khung kiến trúc tăng khả năng duy trì bộ nhớ dài hạn của Large Language Model qua memory stream và controller."
---

# Self-Controlled Memory

Khung Self-Controlled Memory (SCM) [32] tăng khả năng duy trì bộ nhớ dài hạn của [[Large Language Model]] (LLM) thông qua memory stream và cơ chế controller.

## Tổng quan

**Self-Controlled Memory** (viết tắt: **SCM**, trích dẫn `[32]`) là một khung kiến trúc được đề xuất nhằm nâng cao khả năng duy trì [[Long-Term Memory (AI)|bộ nhớ dài hạn]] cho các [[Large Language Model]] (LLM). Trong hệ thống tri thức liên quan đến [[A-MEM (Agentic Memory)]], SCM được ghi nhận như một hướng tiếp cận tập trung vào việc kéo dài và duy trì bộ nhớ của LLM.

## Thành phần và Cơ chế

Theo mô tả hiện có, khung **SCM** thực hiện mục tiêu tăng cường khả năng duy trì bộ nhớ dài hạn của [[Large Language Model|LLM]] dựa trên hai yếu tố cốt lõi:

- **Memory stream:** Thành phần dòng bộ nhớ phục vụ việc lưu giữ thông tin theo dòng thời gian cho LLM.
- **Cơ chế controller:** Thành phần điều khiển kết hợp cùng memory stream để duy trì bộ nhớ dài hạn của LLM.

## Nguồn tham chiếu

- Tài liệu tham khảo được trích dẫn: `[32]` (trong ngữ cảnh nguồn `00_Inbox/2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A.md#chunk_1`, liên kết với [[A-MEM (Agentic Memory)]]).

## Liên quan
- [[MemGPT]]
- [[LoCoMo]]