---
source_count: 1
sources:
- '[[2026-07-23_240514831_HippoRAG|2026-07-23 240514831 HippoRAG]]'
status: draft
summary: Khái niệm mô phỏng khả năng lưu trữ và tích hợp kiến thức dài hạn của con
  người trong AI, bao gồm các framework như HippoRAG.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Long-Term Memory in AI"]
---

# Long-Term Memory (AI)

Long-Term Memory (AI) là một khái niệm trong lĩnh vực AI nhằm mô phỏng khả năng của bộ não con người trong việc lưu trữ một lượng lớn kiến thức về thế giới và liên tục tích hợp thông tin mới mà không làm mất đi những thông tin đã có.

**Thách thức trong AI:**
*   Các [[Large Language Model|LLM]] hiện tại, mặc dù có khả năng ấn tượng, vẫn gặp khó khăn trong việc tích hợp hiệu quả một lượng lớn kinh nghiệm mới sau giai đoạn tiền huấn luyện (pre-training) mà không gặp phải [[Catastrophic Forgetting]].
*   [[Retrieval Augmented Generation|RAG]] đã trở thành giải pháp thực tế cho Long-Term Memory (AI) trong [[Large Language Model|LLM]], cho phép người dùng cung cấp kiến thức mới cho một mô hình tĩnh. Tuy nhiên, các phương pháp RAG hiện tại vẫn còn hạn chế trong việc tích hợp kiến thức sâu rộng qua nhiều đoạn văn bản.

**[[Thuật toán — Graph Boost (PPR)|HippoRAG]] và Long-Term Memory:**
*   [[Hippocampus (HippoRAG)|HippoRAG]] được giới thiệu như một framework truy xuất mới, lấy cảm hứng từ [[Hippocampal Memory Indexing Theory]] của bộ nhớ dài hạn ở người, nhằm mục đích cung cấp một hệ thống Long-Term Memory (AI) hiệu quả hơn cho [[Large Language Model|LLM]].
*   Bằng cách mô phỏng các cơ chế của Neocortex, Hippocampus và Parahippocampal Regions (PHR) thông qua [[Large Language Model|LLM]], [[Knowledge Graph|KG]] và [[Personalized PageRank (PPR)]], HippoRAG cho phép tích hợp kiến thức sâu hơn và hiệu quả hơn từ các trải nghiệm mới, giải quyết các vấn đề như [[Multi-hop Question Answering (QA)]] và [[Knowledge Integration (AI)]].

Mục tiêu cuối cùng của việc phát triển Long-Term Memory (AI) là cho phép các hệ thống AI duy trì một kho kiến thức khổng lồ, liên tục cập nhật, làm nền tảng cho khả năng suy luận và ra quyết định của chúng, tương tự như con người.

## Liên quan
- [[Forgetting curve]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[KV Cache]]
- [[Multimodal AI]]
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]