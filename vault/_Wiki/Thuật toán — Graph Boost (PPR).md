---
type: concept
source_count: 1
sources:
- 2026-07-23_240514831_HippoRAG
status: draft
summary: HippoRAG là khung RAG đa chặng mô phỏng lý thuyết Hippocampal Memory Indexing,
  sử dụng thuật toán Personalized PageRank để tích hợp thông tin hiệu quả.
tags:
- type/concept
updated: '2026-12-06'
aliases: []
---

# HippoRAG

> **Type**: Phương pháp RAG đa chặng ([[Thuật toán — Multi-hop & Bandit|Multi-hop]] RAG Framework)  
> **Summary**: Khung truy hồi tăng cường thế hệ dựa trên lý thuyết lập chỉ mục trí nhớ hồi hải mã ([[Hippocampal Memory Indexing Theory]]), sử dụng thuật toán Personalized [[PageRank]] để tích hợp thông tin và vượt trội hơn các phương pháp [[RAG truyền thống]] trong tác vụ vấn đáp nhiều chặng.  
> **Aliases**: [[Hippocampus (HippoRAG)|HippoRAG]] framework, Hippocampal RAG.

HippoRAG là một mô hình tiên tiến trong lĩnh vực [[Retrieval Augmented Generation]], mô phỏng lại cấu trúc [[Hippocampal Memory Indexing Theory]] và các thành phần của human long-term memory nhằm thực hiện các chức năng phân tách và hoàn thiện mẫu (pattern separation and pattern completion). Bằng cách kết hợp với [[Bản đồ — Thuật toán & Kỹ thuật (toàn bộ)|thuật toán]] [[Personalized PageRank (PPR)]], hệ thống có khả năng tích hợp thông tin trên nhiều đoạn văn bản một cách hiệu quả mà không cần quy trình lặp tốn kém như [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]. 

Trong quá trình indexing (lập chỉ mục), hệ thống sử dụng [[Open Information Extraction (OpenIE)]] và LLMs (ví dụ: GPT-3.5-turbo-1106 với temperature bằng 0 hoặc các biến thể Llama-3.1) để trích xuất các nút danh từ (noun phrase nodes) và cạnh quan hệ từ văn bản. [[Retrieval Encoders|Retrieval encoder]] sẽ bổ sung quan hệ đồng nghĩa khi [[Cosine similarity|độ tương đồng cosine]] giữa các thực thể vượt ngưỡng $\tau = 0.8$. Hệ số giảm chấn (damping factor) của [[Personalized PageRank (PPR)]] được đặt là $0.5$.

Khi đánh giá trên các tập dữ liệu [[MuSiQue (Benchmark)]], [[2WikiMultiHopQA (Benchmark)]], và [[HotpotQA (Benchmark)]], HippoRAG cho thấy khả năng cải thiện độ chính xác, [[F1 Score|điểm F1]] và điểm số R@5 vượt trội (ví dụ đạt R@5 là 89.1 trên [[2WikiMultiHopQA (Benchmark)]] và có thể tăng lên 93.9 khi kết hợp [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]). Tuy nhiên, phân tích lỗi cho thấy các giới hạn về [[Named entity recognition]] (NER) chiếm tới 48% các lỗi trên [[MuSiQue (Benchmark)]], trong khi các lỗi liên quan đến [[Open Information Extraction (OpenIE)]] và [[Personalized PageRank (PPR)]] lần lượt chiếm 28% và 24%.

---

## Liên quan
- [[Đánh giá và Phân tích Thực nghiệm của HippoRAG]]
- [[GraphRAG]]
- [[PageRank]]
- [[Neocortex (HippoRAG)]]
- [[Hippocampus (HippoRAG)]]
- [[Parahippocampal Regions (HippoRAG)]]