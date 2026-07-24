---
source_count: 2
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Agentic RAG

**Agentic RAG** (arXiv 2501.09136, Aditi Singh et al.) là paradigm SOTA nhất hiện tại, nhúng **autonomous AI agents** vào pipeline [[Retrieval Augmented Generation|RAG]]. Thay vì một luồng cố định, các tác nhân này có thể lập kế hoạch, suy luận, sử dụng công cụ và cộng tác để thực hiện các tác vụ phức tạp.

## Mục tiêu
*   **Tự chủ và linh hoạt:** Các tác nhân có thể tự đưa ra quyết định về khi nào, cái gì và làm thế nào để truy xuất, xử lý thông tin.
*   **Giải quyết tác vụ phức tạp:** Xử lý các truy vấn [[Thuật toán — Multi-hop & Bandit|đa bước]] (multi-hop), yêu cầu lập kế hoạch và sử dụng nhiều công cụ.
*   **Cải thiện hiệu suất:** Tối ưu hóa quy trình RAG bằng cách điều chỉnh động các bước dựa trên ngữ cảnh và mục tiêu.

## Bốn Design Patterns (Mẫu thiết kế) chính
1.  **Reflection (Phản tư / Tự đánh giá):** Các tác nhân có khả năng tự đánh giá hiệu suất, nhận diện lỗi và học hỏi từ kinh nghiệm. Ví dụ: [[Self-RAG]] sử dụng [[Reflection Tokens (Self-RAG)]].
2.  **Planning (Lập kế hoạch / Phân rã task):** Các tác nhân có thể tạo ra một kế hoạch hành động tuần tự để đạt được mục tiêu, bao gồm các bước truy xuất, xử lý và tạo sinh.
3.  **Tool Use (Sử dụng công cụ):** Các tác nhân có khả năng lựa chọn và sử dụng các công cụ bên ngoài (ví dụ: web search, SQL, APIs, máy tính) để thu thập thông tin hoặc thực hiện các phép tính.
4.  **Multi-Agent Collaboration (Cộng tác đa tác nhân):** Nhiều tác nhân làm việc cùng nhau, mỗi tác nhân có một vai trò chuyên biệt, để giải quyết một vấn đề chung. Ví dụ: [[MASS-RAG]].

## Taxonomy kiến trúc
Chi tiết phân loại có thể tham khảo tại [[Agentic RAG Taxonomy]]. Dưới đây là các mô hình kiến trúc chính:

| Kiến trúc | Đặc điểm | Phù hợp |
|---|---|---|
| **Single-Agent Router** | Một agent trung tâm định tuyến đến nguồn dữ liệu | Queries đơn giản, latency thấp |
| **Multi-Agent RAG** | Nhiều agent chuyên biệt chạy song song, [[Large Language Model|LLM]] tổng hợp | Multi-domain synthesis |
| **Hierarchical RAG** | Agent cao cấp điều phối agent cấp thấp (ví dụ: [[A-RAG]]) | Tasks phức tạp, độ tin cậy cao |
| **Corrective Agentic RAG** | Vòng phản hồi tự sửa lỗi | High-stakes applications |
| **Graph-Based Agentic RAG** | Kết hợp [[GraphRAG]] với agent reasoning | Knowledge-intensive domains |

## Lưu ý thực tiễn
Agentic RAG KHÔNG nên thay thế hoàn toàn RAG truyền thống. Nó gây thêm coordination complexity, latency, và computational cost. Với simple fact retrieval, [[Modular RAG]] hoặc [[Advanced RAG]] đủ tốt với overhead thấp hơn.

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136> (334 likes trên alphaXiv)

## Liên quan
- [[Advanced RAG]]
- [[A-RAG]]
- [[FLARE]]
- [[Mem0]]
- [[Thuật toán — Radar Concept Auto-Builder]]
- [[Hybrid Retrieval (GraphRAG)]]
- [[IRCoT (Iterative Retrieval with Chain-of-Thought)]]
- [[Microsoft GraphRAG]]
- [[Kiến trúc — Trí nhớ hội thoại (chọn hướng SOTA)]]
- [[Knowledge Integration (AI)]]
- [[Agentic System with Latent Context]]
- [[A-MEM (Agentic Memory)]]
- [[Query Decomposition for RAG- Balancing Exploration-Exploitation]]
- [[AI Hermes (Nous Research)]]
- [[AutoGPT]]
- [[Hermes Agent]]