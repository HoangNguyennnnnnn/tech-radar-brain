---
type: concept
aliases:
- Mem0
source_count: 2
sources:
- 2026-06-21_250419413_Mem0_Building_Production-Ready
- 2026-11-30_arxiv_260512978_Useful_Memories_Become_Faulty_
status: review
tags:
- type/concept
updated: '2026-12-03'
summary: Hệ thống quản lý bộ nhớ thông minh giúp cải thiện hiệu năng LLM thông qua
  tối ưu hóa độ trễ, chi phí token và tích hợp Knowledge Graph.
---

# Mem0

Mem0 là một hệ thống quản lý bộ nhớ thông minh giúp cải thiện hiệu năng [[LLM]] thông qua cơ chế tối ưu hóa độ trễ, chi phí token và tích hợp [[Knowledge Graph]].

## Kiến trúc và Phương pháp
Mem0 được thiết kế nhằm khắc phục các điểm nghẽn về ngữ cảnh và chi phí của các phương pháp [[Long-Context Language Model Inference]] truyền thống. Hệ thống này cung cấp một cấu trúc quản lý bộ nhớ linh hoạt, bao gồm cả biến thể Mem0 with graph memory (Mem0 tích hợp bộ nhớ đồ thị). Nghiên cứu và thông tin chi tiết về hệ thống này đã được công bố chính thức trong tài liệu [[arXiv-2309.11495|arXiv:2504.19413]] (được nộp vào ngày 28 tháng 4 năm 2025).

## Kết quả Thực nghiệm và Hiệu năng
Các đánh giá thực nghiệm cho thấy Mem0 đạt được những cải thiện vượt trội so với các phương pháp [[Full-context KV cache inference]] truyền thống và các mô hình [[Frontier LLMs]]:

| Tiêu chí Đánh giá | So sánh / Cải thiện của Mem0 |
| :--- | :--- |
| **LLM-as-a-Judge Metric** | Cải thiện tương đối **26%** so với OpenAI |
| **Graph Memory Enhancement** | Mem0 with graph memory đạt điểm tổng thể cao hơn khoảng **2%** so với cấu hình cơ sở |
| **Độ trễ p95 Latency** | Thấp hơn **91%** so với phương pháp ngữ cảnh đầy đủ ([[Full-Context KV cache inference vs RAG Benchmarks]]) |
| **Chi phí Token** | Tiết kiệm hơn **90%** chi phí token so với phương pháp ngữ cảnh đầy đủ |

Theo đánh giá độc lập tại NeurIPS 2026 trong paper *Useful Memories Become Faulty When Continuously Updated by LLMs*, Mem0 là một trong bảy framework bộ nhớ đã công bố (cùng LangMem, ProPlay, ACE, AWM, Letta, Dynamic Cheatsheet) được thử với hai backbone (GPT-5.4-mini, Claude Sonnet 5) trên AppWorld, WebShop, ScienceWorld — và **mọi framework đều tụt khỏi đỉnh lợi ích ở ít nhất một thiết lập** khi bộ nhớ được LLM cập nhật liên tục [Faulty Memories, arXiv 2605.12978](https://arxiv.org/abs/2605.12978). Xem [[Thoái hoá bộ nhớ khi LLM gộp liên tục]] và nguyên tắc chữa ở [[Bộ nhớ ưu tiên episode thô (gated consolidation)]].

## Liên quan
- [[Vòng designer tiến hoá skill từ ca khó]]
- [[PagedAttention]]
- [[Các kiểu hỏng của consolidation bộ nhớ]]
- [[Memcached]]
- [[Hệ thống Ngữ cảnh, Truy vấn và Tiện ích Mở rộng trong LLM Wiki]]
- [[LLM Agents & Frameworks]]
- [[A-MEM (Agentic Memory)]]
- [[Thoái hoá bộ nhớ khi LLM gộp liên tục]]
- [[Bộ nhớ ưu tiên episode thô (gated consolidation)]]