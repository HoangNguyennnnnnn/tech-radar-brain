---
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
source_count: 1
sources:
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|A-MEM (arXiv 2502.12110)]]'
status: review
summary: Hệ thống bộ nhớ tự quản cho LLM agent, tổ chức ký ức thành mạng note liên
  kết kiểu Zettelkasten (arXiv 2502.12110).
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# A-MEM (Agentic Memory)

**A-MEM** (Agentic Memory, arXiv 2502.12110, NeurIPS 2025) là hệ thống **bộ nhớ tự quản** cho
[[Large Language Model|LLM]] agent: tổ chức ký ức thành **mạng note liên kết kiểu Zettelkasten** thay vì kho phẳng.

## Cơ chế
- **Note có cấu trúc:** mỗi ký ức mới → 1 note kèm mô tả ngữ cảnh, keyword, tag.
- **Tự liên kết:** phân tích ký ức cũ, tạo link khi có tương đồng ý nghĩa.
- **Memory evolution (cốt lõi):** ký ức mới **kích hoạt cập nhật NGƯỢC** nội dung + tag của note
  CŨ → mạng tự tinh chỉnh, giữ nhất quán. Kết hợp cấu trúc Zettelkasten + quyết định do agent
  điều khiển. Thực nghiệm 6 foundation model vượt baseline SOTA.

## Liên hệ Second Brain
Đây là nền lý thuyết cho lớp **Memory Evolution v4.0** (xem [[Tool — Memory Evolution (tổng quan)]]):
note Zettelkasten ↔ trang wiki nối bằng wikilink; "cập nhật ngược note cũ" ↔ `evolve_neighbors`
+ `merge_page`/`supersede_claim`. So với [[Mem0]] (thiên extract→update fact), A-MEM thiên
**tổ chức mạng + tiến hoá liên kết**.

## Liên quan
- [[Long-Term Memory (AI)]]
- [[Pattern Completion (Memory)]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampal Memory Indexing Theory]]