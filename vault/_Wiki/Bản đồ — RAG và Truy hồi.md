---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-20_GitHub_-_SingggggYeeawesome-llm-knowledg|2026-06-20 GitHub - SingggggYeeawesome-llm-knowledg]]'
status: evergreen
tags:
- domain/ai
- type/moc
type: moc
updated: '2026-07-24'
---

# Bản đồ — RAG và Truy hồi

> **MOC (Map of Content)**: trang điều hướng gom mọi trang về *truy hồi tăng cường sinh* và
> các kỹ thuật nền. Đây là "folder mềm" — một trang có thể nằm trong **nhiều** bản đồ cùng lúc,
> điều mà folder cứng không làm được.

## Cốt lõi
- [[Retrieval Augmented Generation]] — [[Large Language Model|LLM]] truy xuất nguồn ngoài trước khi trả lời; nền của cả cụm.
- [[GraphRAG]] — thêm tầng [[Knowledge Graph]] để trả lời câu hỏi [[Thuật toán — Multi-hop & Bandit|multi-hop]] mà RAG vector thuần còn yếu.

## Khâu "retrieval" dựa trên
- [[Vector Database]] — lưu & tìm vector embedding theo độ gần.
- [[Semantic Search]] — tìm theo *nghĩa*, không khớp từ khoá.
- [[Cosine similarity]] — phép đo "gần nghĩa" thực tế dùng trong search + auto-link.
- [[Knowledge Graph]] — biểu diễn quan hệ thực thể, cho phép đi theo cạnh ([[Thuật toán — Multi-hop & Bandit|traversal]]).

## Nền tảng mô hình
- [[Large Language Model]] — bộ sinh/tổng hợp; "trình biên dịch" của [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]].
- [[Transformer (deep learning)]] — kiến trúc nền của cả LLM lẫn model embedding.
- [[Prompt engineering]] — cấu trúc đầu vào để LLM bám nguồn, không bịa.

## Đối lập trong dự án này
> RAG tra-cứu-lại **mỗi query**; pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** (dự án dùng) biên dịch kiến thức **một lần**
> vào wiki rồi giữ cập nhật. Xem [[Bản đồ — Quản lý tri thức]].


Cập nhật 2026-06-21: Thêm bản đồ chuyên sâu về các biến thể RAG SOTA tại [[Bản đồ — Các biến thể RAG SOTA]], bao gồm: [[Modular RAG]], [[Self-RAG]], [[FLARE]], [[Corrective RAG]], [[Agentic RAG]], và các hướng nghiên cứu mới ([[RAG-RL]], [[Stable-RAG]], [[RAG-MCP]], [[MASS-RAG]], HM-RAG, [[A-RAG]], MRAG, [[GFM-RAG]]).


- **Type**: Map / Technical Architecture
- **Summary**: Tổng quan hệ sinh thái các framework và cơ sở dữ liệu hỗ trợ kỹ thuật [[Retrieval-Augmented Generation]].
- **Aliases**: RAG Ecosystem, Retrieval Frameworks.