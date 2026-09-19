---
source_count: 2
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
- '[[2026-06-23_In_praise_of_memcached|2026-06-23 In praise of memcached]]'
status: draft
summary: Bộ dữ liệu benchmark dùng để đánh giá hiệu suất các hệ thống Question Answering
  trong việc tích hợp thông tin đa nguồn cho các câu hỏi phức tạp.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["MuSiQue"]
---

# MuSiQue (Benchmark)

MuSiQue (Benchmark) là một bộ dữ liệu benchmark phổ biến được sử dụng để đánh giá hiệu suất của các hệ thống Question Answering, đặc biệt là trong bối cảnh [[Multi-hop Question Answering (QA)]].

**Đặc điểm:**
*   MuSiQue (Benchmark) được thiết kế để kiểm tra khả năng của các mô hình trong việc tích hợp thông tin từ nhiều nguồn khác nhau để trả lời các câu hỏi phức tạp.
*   Nó là một trong những benchmark được sử dụng để chứng minh khả năng vượt trội của [[Hippocampus (HippoRAG)|HippoRAG]].

**Kết quả với [[Thuật toán — Graph Boost (PPR)|HippoRAG]]:**
*   HippoRAG đã cho thấy những cải thiện đáng kể về hiệu suất (khoảng 3 điểm) so với các phương pháp [[Retrieval Augmented Generation|RAG]] hiện tại trên bộ dữ liệu MuSiQue (Benchmark).

## Liên quan
- [[ResearchyQuestions Dataset]]
- [[Query Decomposition (RAG)]]
- [[Multimodal RAG]]
- [[LLM-as-a-Judge Framework và Các Benchmark Đánh giá]]
- [[Đánh giá và Thực nghiệm của CoVe]]
- [[HotpotQA (Benchmark)]]
- [[2WikiMultiHopQA (Benchmark)]]
- [[Microsoft GraphRAG]]
- [[RULER (Benchmark)]]
- [[GraphRAG-Bench]]
- [[GraphRAG]]
- [[LongBench (Benchmark)]]
- [[RepLiQA]]

Bài viết blog kỹ thuật mang tựa đề "How Long Does That Response Take… For Real?" xuất bản tháng 5 năm 2026.

> **Type**: Tập dữ liệu đánh giá Vấn đáp Đa chặng ([[Thuật toán — Multi-hop & Bandit|Multi-hop]] QA Dataset)  
> **Summary**: Tập dữ liệu benchmark phức tạp gồm hàng nghìn đoạn văn bản và câu hỏi đa chặng được tổng hợp qua việc kết hợp các câu hỏi đơn chặng.  
> **Aliases**: MuSiQue dataset, MuSiQue.

MuSiQue (Benchmark) là một tập dữ liệu benchmark quan trọng được công bố vào năm 2022 để đánh giá khả năng suy luận đa chặng thông qua việc ghép nối các câu hỏi đơn chặng. Tập dữ liệu này chứa 11,656 đoạn văn bản và 91,729 nút duy nhất. Trong quá trình nghiên cứu và xây dựng cấu trúc tri thức cho các hệ thống như HippoRAG, các nhà nghiên cứu đã trích xuất 239 bộ ba vàng (gold triples) từ 20 ví dụ trong tập huấn luyện (training set) của MuSiQue, với số bước suy luận tối đa được thiết lập là 4 bước.

---

**MuSiQue** là một tập dữ liệu chuẩn mực phục vụ đánh giá các hệ thống trả lời câu hỏi phức tạp. Tập dữ liệu này bao gồm 11.656 phân đoạn văn bản (*passages*) và 91.729 nút duy nhất (*unique nodes*). Trong các nghiên cứu đánh giá và thực nghiệm với [[Hippocampus (HippoRAG)]], số bước suy luận tối đa trên MuSiQue được thiết lập là 4. Ngoài ra, các tác giả trích xuất 239 bộ ba vàng (*gold triples*) từ 20 ví dụ trong tập huấn luyện của MuSiQue để phục vụ đánh giá nội tại (*intrinsic evaluation*).