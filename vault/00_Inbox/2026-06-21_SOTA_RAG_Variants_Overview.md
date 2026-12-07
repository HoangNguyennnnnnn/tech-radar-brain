---
confidence: low
created: 2026-06-21
date: 2026-06-21
ingested_at: '2026-07-24'
ingested_hash: 84c3706cc918e1eb317a68d84fe4bc832f840344
source: alphaxiv-compilation
status: draft
tags:
- RAG
- SOTA
- survey
- AI
type: source
wiki_status: ingested
---

# Tổng quan các biến thể RAG hiệu quả SOTA hiện nay

## 1. Bức tranh tổng thể: Ba thế hệ RAG

Sự phát triển của RAG có thể được chia thành **ba thế hệ chính**:
- **Naive RAG**: Index → Retrieve → Generate (tuyến tính)
- **Advanced RAG**: + Pre/Post processing (query rewriting, re-ranking)
- **Modular RAG**: LEGO-like modules (linh hoạt, tái cấu hình)

Từ Modular RAG phân nhánh ra:
- **Agentic RAG**: Autonomous agents
- **Graph RAG**: Knowledge graphs
- **Multimodal RAG**: Text+Image+Video

## 2. Naive RAG — Nền tảng ban đầu

y = LLM([D_q, q]) trong đó D_q = top-k chunks dựa trên cosine similarity.

Hạn chế: Shallow query understanding, retrieval noise, rigid pipeline.

## 3. Advanced RAG — Tối ưu hóa retrieval

### Pre-retrieval:
- **Query Rewriting (RRR)**: Viết lại query bằng LM nhỏ (T5-large) + RL
- **HyDE**: Tạo tài liệu giả định, dùng embedding của nó để retrieve
- **Query Expansion**: Mở rộng query thành nhiều sub-queries

### Post-retrieval:
- **Re-ranking**: Sắp xếp lại kết quả
- **Chunk compression**: Loại bỏ token dư thừa (LLMLingua)
- **Small-to-Big retrieval**: Retrieve chunks nhỏ, cung cấp chunks lớn cho generation

## 4. Modular RAG — Kiến trúc LEGO

Kiến trúc 3 tầng: Module (M) → Sub-module → Operator

Sáu flow pattern: Linear, Conditional, Branching, Looping, Tuning

## 5. Các biến thể chuyên biệt SOTA

### 5.1 Self-RAG
Huấn luyện LLM tạo reflection tokens: [Retrieve], [IsREL], [IsSUP], [IsUSE]
Ưu điểm: Không retrieve khi không cần. Nhược điểm: Cần fine-tuning.

### 5.2 FLARE (Forward-Looking Active Retrieval)
Lặp có điều kiện: sinh câu → nếu token xác suất thấp → trigger retrieval → regenerate.

### 5.3 Corrective RAG (CRAG)
Đánh giá chất lượng sau retrieve: score cao → dùng; thấp → tìm web; mơ hồ → kết hợp.

### 5.4 Graph RAG
Tích hợp Knowledge Graph: Node Connectivity, Hierarchical Knowledge, Multi-hop Reasoning.
GFM-RAG: Graph Foundation Model cho graph retrieval generalize qua nhiều domain.

### 5.5 Agentic RAG
Nhúng autonomous AI agents vào pipeline RAG.
Taxonomy: Single-Agent Router, Multi-Agent, Hierarchical, Corrective Agentic, Graph-Based Agentic.
4 design patterns: Reflection, Planning, Tool Use, Multi-Agent Collaboration.

### 5.6 A-RAG (2026)
Hierarchical retrieval interfaces, tận dụng reasoning của frontier LLMs.

### 5.7 Multimodal RAG (MRAG)
Xử lý text, images, videos đồng thời.

### 5.8 HM-RAG
Hierarchical Multi-Agent Multimodal RAG — hội tụ nhiều xu hướng SOTA.

## 6. Hướng nghiên cứu nổi bật
- RAG-RL: Curriculum learning train cả retriever lẫn generator
- Stable-RAG: Giải quyết hallucination do thứ tự documents
- RAG-MCP: Giải quyết prompt bloat khi chọn từ hàng ngàn tools
- MASS-RAG: Multi-agent synthesis xử lý context nhiễu

## Links
- https://alphaxiv.org/abs/2407.21059 (Modular RAG)
- https://alphaxiv.org/abs/2501.09136 (Agentic RAG)
- https://alphaxiv.org/abs/2506.05690 (Graph RAG)
- https://alphaxiv.org/abs/2502.01113 (GFM-RAG)
- https://alphaxiv.org/abs/2602.03442 (A-RAG)
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 (HM-RAG)
- https://alphaxiv.org/abs/2503.12759 (RAG-RL)
- https://alphaxiv.org/abs/2601.02993 (Stable-RAG)
- https://alphaxiv.org/abs/2505.03275 (RAG-MCP)
- https://alphaxiv.org/abs/2604.18509 (MASS-RAG)