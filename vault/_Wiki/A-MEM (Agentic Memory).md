---
aliases:
- A-MEM
- Agentic Memory
- Bộ nhớ tác tử
source_count: 3
sources:
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|A-MEM (arXiv 2502.12110)]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A|2026-06-21 250212110 A-MEM
  Agentic Memory for LLM A]]'
status: review
summary: Hệ thống bộ nhớ tự quản cho LLM agent, tổ chức ký ức thành mạng note liên
  kết kiểu Zettelkasten (arXiv 2502.12110).
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

**A-MEM** (Agentic Memory, arXiv 2502.12110, NeurIPS 2025, công bố bởi Wujiang Xu và các cộng sự) là hệ thống **bộ nhớ mang tính tác nhân (agentic memory system)** cho [[AI Agent]] dựa trên [[Large Language Model|LLM]]. Hệ thống này giải quyết hạn chế của các phương pháp lưu trữ truyền thống vốn thiếu khả năng tổ chức phức tạp và độ thích ứng linh hoạt trên nhiều tác vụ khác nhau bằng cách tổ chức ký ức thành **mạng lưới liên kết chặt chẽ kiểu [[Zettelkasten]]** thay vì kho phẳng.

## Nguyên lý hoạt động và Cấu trúc
Lấy cảm hứng từ phương pháp [[Zettelkasten]] và [[Personal Knowledge Management]], A-MEM tổ chức tri thức thông qua cơ chế lập chỉ mục và liên kết động (dynamic indexing and linking):

1. **Tạo ghi chú có cấu trúc:** Khi một ký ức mới được đưa vào, hệ thống tạo ra một ghi chú (note) toàn diện chứa nhiều thuộc tính cấu trúc bao gồm mô tả ngữ cảnh, từ khóa (keywords) và thẻ (tags).
2. **Thiết lập liên kết ngữ nghĩa (Tự liên kết):** Hệ thống phân tích lịch sử trí nhớ để tìm ra các điểm tương đồng ý nghĩa và thiết lập các mối nối (links) tương ứng.
3. **Tiến hóa trí nhớ (Memory Evolution - Cốt lõi):** Quá trình nạp ký ức mới có thể kích hoạt việc **cập nhật ngược** nội dung, ngữ cảnh và thuộc tính của các ký ức lịch sử sẵn có (note cũ). Cơ chế này giúp mạng lưới tự tinh chỉnh, giữ tính nhất quán và làm sâu sắc thêm hiểu biết của mạng lưới [[Knowledge Graph]]. Đây là sự kết hợp giữa cấu trúc [[Zettelkasten]] và quyết định do agent điều khiển.

## Đánh giá hiệu quả
Các thử nghiệm thực nghiệm trên 6 mô hình nền tảng ([[Frontier LLMs]]) cho thấy A-MEM mang lại sự cải thiện vượt trội so với các [[Long-Term Memory (AI)]] và baseline SOTA hiện có.

## Liên hệ Second Brain
Đây là nền lý thuyết cho lớp **Memory Evolution v4.0** (xem [[Tool — Memory Evolution (tổng quan)]]):
- Note [[Zettelkasten]] ↔ trang wiki nối bằng wikilink.
- "Cập nhật ngược note cũ" ↔ `evolve_neighbors` + `merge_page`/`supersede_claim`.
- So với [[Mem0]] (thiên về trích xuất và cập nhật fact: extract→update fact), A-MEM thiên về **tổ chức mạng + tiến hoá liên kết**.

## Liên quan
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Retrieval Augmented Generation]]
- [[Long-Context Language Model Inference]]
- [[Agentic RAG Taxonomy]]
- [[Agentic System with Latent Context]]
- [[AI Hermes (Nous Research)]]
- [[Agentic RAG]]
- [[AI Agent]]
- [[Long-Term Memory (AI)]]
- [[Pattern Completion (Memory)]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampal Memory Indexing Theory]]
- [[Mem0]]
- [[Zettelkasten]]
- [[Knowledge Graph]]
- [[Frontier LLMs]]