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

**Large Language Model (LLM)** là một loại mô hình ngôn ngữ thuộc [[Machine Learning]] (mạng nơ-ron) được huấn luyện trên một lượng lớn dữ liệu văn bản (corpus khổng lồ) để hiểu, tạo và xử lý ngôn ngữ tự nhiên. Chúng thường dựa trên [[Kiến trúc Transformer]] (hoặc [[Transformer (deep learning)]]) và là công nghệ nền tảng cho chatbot hiện đại cũng như nhiều tiến bộ gần đây trong [[Công nghệ Tạo sinh]].

Dữ liệu huấn luyện thiên lệch hoặc sai lệch có thể làm đầu ra kém tin cậy (gây ra lỗi, định kiến) — đó là lý do dự án nhấn mạnh **trích nguồn** và gắn cờ chưa kiểm chứng.

## Đặc điểm chính
*   **Quy mô lớn**: Có hàng tỷ đến hàng nghìn tỷ tham số, cho phép chúng học được các mẫu phức tạp trong ngôn ngữ.
*   **Khả năng mới nổi (Emergent abilities)**: Xuất hiện rõ rệt khi mô hình đạt quy mô lớn.
*   **[[Huấn luyện tiền liên tục (Continual Pre-training)]]**: Được huấn luyện trên một tập dữ liệu khổng lồ không giám sát, sau đó có thể được tinh chỉnh cho các tác vụ cụ thể.
*   **Khả năng tổng quát hóa**: Có thể thực hiện các tác vụ mà chúng chưa từng được huấn luyện trực tiếp thông qua [[Prompt engineering]] hoặc [[Chain-of-Thought]].
*   **Đa nhiệm**: Có thể sinh, tóm tắt, dịch, phân tích văn bản, trả lời câu hỏi và tạo văn bản sáng tạo.

## Vai trò trong dự án
LLM đóng vai trò là "trình biên dịch" trong [[LLM Wiki Pattern by Andrej Karpathy|pattern LLM-Wiki]]: đọc nguồn thô **một lần** rồi tổng hợp thành trang wiki (xem [[Tool — Ingest & WiCER]]). Khác với [[Retrieval Augmented Generation|RAG]] (phải tra-cứu-lại mỗi khi có query), ở đây LLM thực hiện **biên dịch tích luỹ** rồi tái sử dụng — giúp tiết kiệm token và tạo ra sự tích lũy kiến thức (compounding).

## Ứng dụng và vai trò trong các hệ thống AI
*   **[[Retrieval Augmented Generation]] (RAG)**: LLM là thành phần tạo sinh chính trong RAG, sử dụng thông tin được truy xuất từ [[Knowledge base]] để tạo ra câu trả lời chính xác, cập nhật và giảm thiểu lỗi.
*   **[[GraphRAG]]**: GraphRAG là sự kết hợp giữa **Đồ thị tri thức (Knowledge Graphs)** và **RAG truyền thống (Retrieval-Augmented Generation)**. Trong kiến trúc này, LLM đóng vai trò quan trọng trong bước [[Entity-Relation Extraction]], nơi chúng trích xuất các Thực thể (Nodes) và Mối quan hệ (Edges) từ văn bản để xây dựng [[Knowledge Graph|Đồ thị tri thức]].
*   **[[AI Agent]]**: LLM thường là "bộ não" của các [[AI Agent]], chịu trách nhiệm lập kế hoạch, suy luận và ra quyết định.
*   **[[Nén mô hình ngôn ngữ lớn]]**: Các kỹ thuật như [[LoRA (Low-Rank Adaptation)]] hoặc [[KV Cache Optimization]] được sử dụng để tối ưu hóa hiệu suất và chi phí vận hành của LLM.
*   **[[Hallucination (LLM)]]**: Một thách thức lớn của LLM là xu hướng tạo ra thông tin sai lệch (hallucination), thiên lệch (bias) và các giới hạn về khả năng suy luận (reasoning limitations). Các kỹ thuật như RAG được phát triển để giảm thiểu vấn đề này.

## Các kỹ thuật huấn luyện & tối ưu hóa
*   **Tinh chỉnh & Căn chỉnh**: Instruction tuning, RLHF (Reinforcement Learning from Human Feedback), DPO (Direct Preference Optimization).
*   **Fine-tuning hiệu quả**: LoRA fine-tuning.

## Các cột mốc & Mô hình nổi bật
*   **Các cột mốc lịch sử (Milestones)**: GPT-3 (175B, 2020), PaLM (540B, 2022), GPT-4 (2023), Llama (Meta).
*   **Các mô hình tiêu biểu**:
    *   [[Llama 3.1 8B]]
    *   [[Hermes 3 (LLM)]]
    *   [[BloombergGPT]]
    *   [[Qwen3-4B-Instruct-2507]]

## Liên quan
- [[Multimodal AI]]
- [[Wiki Index]]
- [[LLM Agents & Frameworks]]
- [[Non-neural network AI]]
- [[Two-Vault Model (LLM Wiki)]]
- [[Learning Layers (LLM Wiki)]]

## Nguồn
- Wikipedia: Large language model