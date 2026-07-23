---
source_count: 1
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
---

# Agentic RAG

**Agentic RAG** (arXiv 2501.09136, Aditi Singh et al.) là paradigm SOTA nhất hiện tại, nhúng **autonomous AI agents** vào pipeline [[Retrieval Augmented Generation|RAG]].

Agents tận dụng 4 **agentic design patterns**: Reflection (tự đánh giá), Planning (phân rã task), Tool Use (web search, SQL, APIs), Multi-Agent Collaboration (phân chia công việc).

## Taxonomy kiến trúc
| Kiến trúc | Đặc điểm | Phù hợp |
|---|---|---|
| **Single-Agent Router** | Một agent trung tâm định tuyến đến nguồn dữ liệu | Queries đơn giản, latency thấp |
| **Multi-Agent RAG** | Nhiều agent chuyên biệt chạy song song, [[Large Language Model|LLM]] tổng hợp | Multi-domain synthesis |
| **Hierarchical RAG** | Agent cao cấp điều phối agent cấp thấp | Tasks phức tạp, độ tin cậy cao |
| **Corrective Agentic RAG** | Vòng phản hồi tự sửa lỗi | High-stakes applications |
| **Graph-Based Agentic RAG** | Kết hợp [[GraphRAG]] với agent reasoning | Knowledge-intensive domains |

## Lưu ý thực tiễn
Agentic RAG KHÔNG nên thay thế hoàn toàn RAG truyền thống. Nó gây thêm coordination complexity, latency, và computational cost. Với simple fact retrieval, [[Modular RAG]] đủ tốt với overhead thấp hơn.

## Nguồn
- arXiv 2501.09136 (334 likes trên alphaXiv)

## Liên quan
- [[A-MEM (Agentic Memory)]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[AI Hermes (Nous Research)]]
- [[AutoGPT]]
- [[Hermes Agent]]

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136>