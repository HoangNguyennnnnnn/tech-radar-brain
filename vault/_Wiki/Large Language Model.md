---
aliases:
- LLM
- Mô hình ngôn ngữ lớn
source_count: 1
sources:
- '[[Large_language_model|Wikipedia: Large language model]]'
status: review
summary: Mạng nơ-ron huấn luyện trên khối văn bản khổng lồ cho NLP, đặc biệt là sinh
  ngôn ngữ; nền của chatbot hiện đại.
tags:
- type/concept
- domain/ai
type: concept
updated: '2026-07-24'
---

# Large Language Model

**Large Language Model (LLM)** là mạng nơ-ron huấn luyện trên khối lượng văn bản khổng lồ cho các
tác vụ xử lý ngôn ngữ tự nhiên — đặc biệt là **sinh ngôn ngữ**. LLM có thể sinh, tóm tắt, dịch,
phân tích văn bản; là công nghệ nền của chatbot hiện đại. Dữ liệu huấn luyện thiên lệch/sai làm
đầu ra kém tin cậy → đó là lý do dự án nhấn mạnh **trích nguồn** và gắn cờ chưa kiểm chứng.

## Vai trò trong dự án
LLM là "trình biên dịch" trong [[LLM Wiki Pattern by Andrej Karpathy|pattern LLM-Wiki]]: đọc nguồn
thô **một lần** rồi tổng hợp thành trang wiki (xem [[Tool — Ingest & WiCER]]). Khác
[[Retrieval Augmented Generation|RAG]] (tra-cứu-lại mỗi query), ở đây LLM **biên dịch tích luỹ**
rồi tái dùng — tiết kiệm token, kiến thức compounding.

## Liên quan
- [[Qwen3-4B-Instruct-2507]]
- [[Transformer (deep learning)]] — kiến trúc nền của hầu hết LLM.
- [[Prompt engineering]] — cách "ra lệnh" cho LLM.
- [[Retrieval Augmented Generation]] · [[GraphRAG]] — bơm ngữ cảnh ngoài vào LLM.
- [[Hermes 3 (LLM)]] — một dòng LLM mở.

## Nguồn
- [[Large_language_model|Wikipedia: Large language model]]