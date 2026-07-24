---
aliases:
- RAG
- Retrieval Augmented Generation
- Sinh tăng cường truy hồi
source_count: 5
sources:
- '[[Retrieval_augmented_generation|Wikipedia: RAG]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
- '[[2026-05-29_Tim_hieu_ve_GraphRAG_v2|2026-05-29 Tim hieu ve GraphRAG v2]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
- 00_Inbox\Retrieval_augmented_generation.md
status: review
summary: Cho LLM truy xuất + chèn thông tin từ nguồn ngoài trước khi trả lời, thay
  vì chỉ dựa tri thức đã huấn luyện.
tags:
- domain/ai
- type/concept
type: concept
updated: '2026-07-24'
---

# Retrieval Augmented Generation

**Retrieval Augmented Generation (RAG)** (đề xuất năm 2020 bởi Lewis et al., Facebook AI Research) là một kiến trúc kết hợp khả năng tạo sinh của [[Large Language Model|mô hình ngôn ngữ]] (parametric memory - pre-trained LLM) với khả năng truy xuất thông tin từ một kho tri thức bên ngoài (non-parametric memory - external knowledge retrieval). 

RAG cho phép [[Large Language Model|LLM]] truy xuất và chèn thông tin mới từ nguồn ngoài trước khi trả lời, thay vì chỉ dựa vào tri thức đã huấn luyện. Bằng cách tham chiếu một tập tài liệu được chỉ định, LLM có thể sử dụng được dữ liệu **cập nhật** hoặc **riêng tư** (dữ liệu nội bộ công ty) mà model chưa từng thấy trong quá trình huấn luyện, giúp giải quyết triệt để vấn đề hallucination và knowledge cutoff.

> [!warning] So sánh với LLM-Wiki
> Đối lập với pattern **[[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]]** (dự án này dùng): RAG tra-cứu-lại mỗi query; [[LLM Wiki Pattern by Andrej Karpathy|LLM-Wiki]] biên dịch kiến thức MỘT LẦN vào wiki rồi giữ cập nhật.

## Nguyên lý hoạt động (Pipeline chuẩn)

Một pipeline RAG tiêu chuẩn hoạt động qua 3 bước chính:

1. **Truy vấn (Query):** Người dùng đưa ra một truy vấn.
2. **Truy xuất (Retrieval):** Một bộ truy xuất (retriever - dense/sparse) tìm kiếm các tài liệu hoặc đoạn văn (chunks) liên quan nhất từ một [[Knowledge base|cơ sở tri thức]] bên ngoài (như [[Vector Database]], [[Knowledge Graph]], hoặc các tài liệu văn bản thông thường). Quá trình này thường dựa trên [[Semantic Search]] (tìm theo nghĩa, không phải khớp từ khoá) hoặc các thuật toán truyền thống như [[Thuật toán — BM25]].
3. **Tạo sinh có điều kiện (Conditional Generation):** Các tài liệu được truy xuất (retrieved documents) cùng với truy vấn ban đầu được đưa vào ngữ cảnh (context) của [[Large Language Model|LLM]]. LLM (generator) sử dụng thông tin này để tạo ra câu trả lời (answer) chính xác và có căn cứ.

## Ưu điểm và Hạn chế

### Ưu điểm
* **Cập nhật tri thức:** Cho phép [[Large Language Model|LLM]] truy cập thông tin mới nhất mà không cần huấn luyện lại toàn bộ mô hình.
* **Giảm [[Hallucination (LLM)|hallucination]]:** Cung cấp căn cứ thực tế cho câu trả lời, giảm khả năng tạo ra thông tin sai lệch.
* **Tính minh bạch và có thể kiểm chứng:** Câu trả lời có thể được truy ngược về các nguồn tài liệu đã được truy xuất, tăng cường khả năng giải thích (explainability).
* **Xử lý thông tin chuyên biệt:** Cho phép LLM hoạt động hiệu quả trong các lĩnh vực chuyên môn sâu hoặc dữ liệu nội bộ của tổ chức ([[Enterprise AI]] và [[Personal Knowledge Management]]).

### Hạn chế
* **Độ trễ truy xuất (Retrieval Latency):** Việc truy xuất tài liệu tại thời điểm truy vấn có thể gây ra độ trễ, ảnh hưởng đến tốc độ suy luận và [[LLM Serving]].
* **Nhiễu truy xuất (Retrieval Noise):** Bộ truy xuất có thể lấy ra các tài liệu không liên quan hoặc chứa thông tin nhiễu, làm giảm chất lượng câu trả lời.
* **Hạn chế với câu hỏi phức tạp:** RAG vector thuần thường gặp khó khăn với các [[Multi-hop Question Answering (QA)|câu hỏi đa bước]] hoặc [[Global Queries]] (câu hỏi vĩ mô) cần liên kết nhiều thực thể cách xa nhau.

## Sự phát triển và các Biến thể nâng cao

RAG đã tiến hóa qua nhiều thế hệ kiến trúc:
* **[[Naive RAG]]**: Pipeline cơ bản (Retrieve -> Read).
* **[[Advanced RAG]]**: Bổ sung các kỹ thuật tối ưu hóa trước và sau truy xuất (như [[Query Decomposition (RAG)]], [[Chunk Compression (RAG)]], và [[Thuật toán — Reranker (Cross-Encoder)|Reranker]]).
* **[[Modular RAG]]**: Chia nhỏ RAG thành các module có thể tùy chỉnh và tái cấu trúc linh hoạt.

Các biến thể chuyên biệt tiêu biểu:
* **[[GraphRAG]]**: Kết hợp [[Knowledge Graph|Đồ thị tri thức]] để đi theo quan hệ thực thể, giúp giải quyết các câu hỏi phức tạp và tổng hợp thông tin vĩ mô.
* **[[Agentic RAG]]**: Sử dụng [[AI Agent]] để lập kế hoạch truy xuất và tạo sinh thông tin một cách chủ động.
* **[[Corrective RAG]]**: Tích hợp cơ chế tự sửa lỗi hoặc xác minh thông tin.
* **[[Self-RAG]]**: Mô hình tự đánh giá và cải thiện quá trình truy xuất và tạo sinh thông qua [[Reflection Tokens (Self-RAG)]].
* **[[FLARE]]**: Truy xuất chủ động khi mô hình nhận thấy sự thiếu hụt tri thức trong quá trình tạo sinh.
* **[[Multimodal RAG]]**: Mở rộng khả năng truy xuất và tạo sinh trên nhiều loại dữ liệu (hình ảnh, âm thanh, v.v.).

## So sánh với Streaming Knowledge Compilation

[[Streaming Knowledge Compilation]] và các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] (như [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] và [[Online WiCER]]) được giới thiệu như một giải pháp thay thế hấp dẫn cho RAG. 

Thay vì truy xuất tài liệu tại thời điểm truy vấn, các hệ thống này biên dịch một corpus thành một wiki có cấu trúc và điền trước [[KV Cache]] của [[Large Language Model|LLM]]. Điều này cho phép suy luận nhanh, có căn cứ mà không gặp độ trễ truy xuất, đổi lại là chi phí biên dịch ban đầu. Mặc dù RAG là một kỹ thuật mạnh mẽ, các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] cung cấp một hướng tiếp cận tối ưu hơn về mặt độ trễ trong các môi trường thông tin thay đổi liên tục.

## Nguồn
- Wikipedia: Retrieval-augmented generation

## Liên quan
* [[Information retrieval]]
* [[A-MEM (Agentic Memory)]]
* [[vLLM]]
* [[LLMLingua]]
* [[Named entity recognition]]
* [[Long-Context Language Model Inference]]
* [[Chunk Compression (RAG)]]
* [[Reflection Tokens (Self-RAG)]]
* [[Re-ranking (RAG)]]
* [[Agentic System with Latent Context]]
* [[Self-verification (LLM)]]
* [[Entity-Relation Extraction]]
* [[Hybrid Retrieval (GraphRAG)]]
* [[LLM Serving]]
* [[Corrective RAG]]
* [[Self-RAG]]
* [[Regret Analysis (Online WiCER)]]
* [[Neocortex (HippoRAG)]]
* [[Retrieval Encoders]]
* [[Generation-time correction (LLM)]]
* [[Adaptive Retrieval (MRL)]]
* [[LLM-as-Judge Evaluation]]
* [[RepLiQA]]
* [[FLARE]]
* [[Prompt engineering]]
* [[Context Bottleneck]]