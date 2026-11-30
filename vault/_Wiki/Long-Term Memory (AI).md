---
type: concept
source_count: 5
sources:
- 2026-07-23_240514831_HippoRAG
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
- 2026-11-30_arxiv_260518421_EvoMemBench_Benchmarking_Agent
- 2026-11-30_arxiv_260202474_MemSkill_Learning_and_Evolving
- 2026-11-30_arxiv_260202007_Beyond_RAG_for_Agent_Memory_Re
status: draft
summary: Khái niệm mô phỏng khả năng lưu trữ và tích hợp kiến thức dài hạn của con
  người trong AI, bao gồm các framework như HippoRAG.
tags:
- type/concept
updated: '2026-11-30'
aliases:
- Long-Term Memory in AI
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
- [[Neocortex (HippoRAG)]]
- [[Parahippocampal Regions (HippoRAG)]]
- [[Forgetting curve]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[KV Cache]]
- [[Multimodal AI]]
- [[A-MEM (Agentic Memory)]]
- [[Mem0]]

## Cập nhật [2026-11-30]

**Nghiên cứu NeurIPS 2026 về bộ nhớ dài hạn của agent** (đã nạp 2026-11-30):
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]] — bộ nhớ dạng bài học do LLM viết lại liên tục tăng rồi tụt, có khi dưới mức không nhớ gì; chữa bằng [[Bộ nhớ ưu tiên episode thô (gated consolidation)]] [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978).
- [[EvoMemBench]] — so 15 phương pháp bộ nhớ với baseline ngữ cảnh dài; baseline ngữ cảnh dài vẫn rất mạnh, phương pháp bộ nhớ giữ tốt nhưng sửa kém ([[Sửa bộ nhớ khi bằng chứng mâu thuẫn (memory revision)]]) [EvoMemBench, arXiv 2605.18421](https://arxiv.org/abs/2605.18421).
- [[MemSkill]] — thao tác bộ nhớ thành kỹ năng học được, tiến hoá từ ca khó [MemSkill, arXiv 2602.02474](https://arxiv.org/abs/2602.02474).
- [[xMemory]] — tách bằng chứng trước khi gộp nhóm, truy hồi từ trên xuống, chỉ mở văn bản gốc khi giảm bất định [xMemory, arXiv 2602.02007](https://arxiv.org/abs/2602.02007).