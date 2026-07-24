---
aliases:
- LLM
- Mô hình ngôn ngữ lớn
source_count: 3
sources:
- '[[Large_language_model|Wikipedia: Large language model]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- 00_Inbox\Large_language_model.md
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
- [[Multimodal AI]]
- [[Wiki Index]]
- [[LLM Agents & Frameworks]]
- [[Non-neural network AI]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Learning Layers (LLM Wiki)]]
- [[Qwen3-4B-Instruct-2507]]
- [[Transformer (deep learning)]] — kiến trúc nền của hầu hết LLM.
- [[Prompt engineering]] — cách "ra lệnh" cho LLM.
- [[Retrieval Augmented Generation]] · [[GraphRAG]] — bơm ngữ cảnh ngoài vào LLM.
- [[Hermes 3 (LLM)]] — một dòng LLM mở.

## Nguồn
- Wikipedia: Large language model

## Cập nhật [2026-07-24]

Large Language Model (LLM) là một loại [[Machine Learning]] mô hình ngôn ngữ được huấn luyện trên một lượng lớn dữ liệu văn bản để hiểu, tạo và xử lý ngôn ngữ tự nhiên. Chúng thường dựa trên [[Kiến trúc Transformer]] và có khả năng thực hiện nhiều tác vụ ngôn ngữ khác nhau như dịch thuật, tóm tắt, trả lời câu hỏi và tạo văn bản sáng tạo.

**Đặc điểm chính:**
*   **Quy mô lớn**: Có hàng tỷ đến hàng nghìn tỷ tham số, cho phép chúng học được các mẫu phức tạp trong ngôn ngữ.
*   **[[Huấn luyện tiền liên tục (Continual Pre-training)]]**: Được huấn luyện trên một tập dữ liệu khổng lồ không giám sát, sau đó có thể được tinh chỉnh cho các tác vụ cụ thể.
*   **Khả năng tổng quát hóa**: Có thể thực hiện các tác vụ mà chúng chưa từng được huấn luyện trực tiếp thông qua [[Prompt engineering]] hoặc [[Chain-of-Thought]].

**Ứng dụng và vai trò trong các hệ thống AI:**
*   **[[Retrieval Augmented Generation]] (RAG)**: LLM là thành phần tạo sinh chính trong RAG, sử dụng thông tin được truy xuất từ [[Knowledge base]] để tạo ra câu trả lời chính xác và cập nhật.
*   **[[GraphRAG]]**: Trong kiến trúc [[GraphRAG]], LLM đóng vai trò quan trọng trong bước [[Entity-Relation Extraction]], nơi chúng trích xuất các Thực thể (Nodes) và Mối quan hệ (Edges) từ văn bản để xây dựng [[Knowledge Graph|Đồ thị tri thức]] (Knowledge Graphs).
*   **[[AI Agent]]**: LLM thường là "bộ não" của các [[AI Agent]], chịu trách nhiệm lập kế hoạch, suy luận và ra quyết định.
*   **[[Nén mô hình ngôn ngữ lớn]]**: Các kỹ thuật như [[LoRA (Low-Rank Adaptation)]] hoặc [[KV Cache Optimization]] được sử dụng để tối ưu hóa hiệu suất và chi phí của LLM.
*   **[[Hallucination (LLM)]]**: Một thách thức lớn của LLM là xu hướng tạo ra thông tin sai lệch, và các kỹ thuật như RAG được phát triển để giảm thiểu vấn đề này.

**Các mô hình nổi bật:**
*   [[Llama 3.1 8B]]
*   [[Hermes 3 (LLM)]]
*   [[BloombergGPT]]
*   [[Qwen3-4B-Instruct-2507]]

LLM là nền tảng cho nhiều tiến bộ gần đây trong [[Công nghệ Tạo sinh]] và đang thay đổi cách chúng ta tương tác với máy tính và thông tin.

## Cập nhật [2026-07-24]

Nguồn Wikipedia bổ sung: Large language model (LLM) là mạng nơ-ron huấn luyện trên corpus văn bản khổng lồ. Milestone: GPT-3 (175B, 2020), PaLM (540B, 2022), GPT-4 (2023), Llama (Meta). Emergent abilities xuất hiện ở quy mô lớn. Vấn đề: hallucination, bias, reasoning limitations. Kỹ thuật: RLHF, DPO, instruction tuning, LoRA fine-tuning.