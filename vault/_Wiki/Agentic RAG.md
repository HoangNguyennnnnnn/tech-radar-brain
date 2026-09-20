---
source_count: 2
sources: ["2026-06-21_SOTA_RAG_Variants_Overview"]
status: review
tags:
- type/note
type: note
updated: '2026-07-24'
summary: "Agentic RAG là paradigm SOTA tích hợp autonomous AI agents vào pipeline RAG, cho phép hệ thống tự lập kế hoạch, suy luận và sử dụng công cụ linh hoạt."
aliases: ["Agentic Retrieval-Augmented Generation"]
---

**Agentic RAG** (arXiv:2501.09136, Aditi Singh et al.) là paradigm SOTA nhất hiện tại, nhúng các **autonomous AI agents** vào pipeline RAG. Thay vì một luồng cố định (rigid pipeline), các tác nhân này có thể tự lập kế hoạch, suy luận, sử dụng công cụ và cộng tác để thực hiện các tác vụ phức tạp.

Theo [[Bản đồ — Các biến thể RAG SOTA]], Agentic RAG là một nhánh tiến hóa trực tiếp từ [[Modular RAG]], nâng cao khả năng tự quyết của hệ thống.

## Mục tiêu
*   **Tự chủ và linh hoạt:** Các tác nhân có thể tự đưa ra quyết định về khi nào, cái gì và làm thế nào để truy xuất, xử lý thông tin.
*   **Giải quyết tác vụ phức tạp:** Xử lý các truy vấn [[2WikiMultiHopQA (Benchmark)|đa bước]] ([[Thuật toán — Multi-hop & Bandit|multi-hop]]), yêu cầu lập kế hoạch và sử dụng nhiều công cụ.
*   **Cải thiện hiệu suất:** Tối ưu hóa quy trình RAG bằng cách điều chỉnh động các bước dựa trên ngữ cảnh và mục tiêu.

## Bốn Design Patterns (Mẫu thiết kế) chính
1.  **Reflection (Phản tư / Tự đánh giá):** Các tác nhân có khả năng tự đánh giá hiệu suất, nhận diện lỗi và học hỏi từ kinh nghiệm. Ví dụ tiêu biểu là [[Self-RAG]] sử dụng các reflection tokens ([Retrieve], [IsREL], [IsSUP], [IsUSE]).
2.  **Planning (Lập kế hoạch / Phân rã task):** Các tác nhân có thể tạo ra một kế hoạch hành động tuần tự để đạt được mục tiêu, bao gồm các bước truy xuất, xử lý và tạo sinh.
3.  **Tool Use (Sử dụng công cụ):** Các tác nhân có khả năng lựa chọn và sử dụng các công cụ bên ngoài (ví dụ: web search, SQL, APIs, máy tính) để thu thập thông tin hoặc thực hiện các phép tính.
4.  **Multi-Agent Collaboration (Cộng tác đa tác nhân):** Nhiều tác nhân làm việc cùng nhau, mỗi tác nhân có một vai trò chuyên biệt, để giải quyết một vấn đề chung. Ví dụ: [[MASS-RAG]].

## Taxonomy kiến trúc
Chi tiết phân loại có thể tham khảo tại [[Agentic RAG Taxonomy]]. Dưới đây là các mô hình kiến trúc chính:

| Kiến trúc | Đặc điểm | Phù hợp |
|---|---|---|
| **Single-Agent Router** | Một agent trung tâm định tuyến đến nguồn dữ liệu | Queries đơn giản, latency thấp |
| **Multi-Agent RAG** | Nhiều agent chuyên biệt chạy song song, tổng hợp kết quả | Multi-domain synthesis |
| **Hierarchical RAG** | Agent cao cấp điều phối agent cấp thấp (ví dụ: [[A-RAG]]) | Tasks phức tạp, độ tin cậy cao |
| **Corrective Agentic RAG** | Vòng phản hồi tự sửa lỗi (kết hợp [[Corrective RAG]]) | High-stakes applications |
| **Graph-Based Agentic RAG** | Kết hợp [[GraphRAG]] với agent reasoning | Knowledge-intensive domains |

## Lưu ý thực tiễn
Agentic RAG KHÔNG nên thay thế hoàn toàn [[RAG truyền thống]]. Nó gây thêm coordination complexity, latency, và computational cost. Với các tác vụ truy xuất dữ liệu đơn giản (simple fact retrieval), [[Advanced RAG]] đủ tốt với overhead thấp hơn nhiều.

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136> (334 likes trên alphaXiv)

## Liên quan
- [[GraphRAG-Bench]]
- [[RAG truyền thống]]
- [[Multimodal RAG]]
- [[Bản đồ — Các biến thể RAG SOTA]]
- [[Advanced RAG]]
- [[A-RAG]]
- [[FLARE]]
- [[Self-RAG]]
- [[MASS-RAG]]
- [[Corrective RAG]]
- [[AI Agent]]
- [[AutoGPT]]
- [[Agentic System with Latent Context]]
- [[A-MEM (Agentic Memory)]]

## Bổ sung định lượng từ nguồn

## Links
- https://alphaxiv.org/abs/2407.21059 ([[Modular RAG]])
- https://alphaxiv.org/abs/2501.09136 (Agentic RAG)
- https://alphaxiv.org/abs/2506.05690 ([[GraphRAG|Graph RAG]])
- https://alphaxiv.org/abs/2502.01113 ([[GFM-RAG]])
- https://alphaxiv.org/abs/2602.03442 ([[A-RAG]])
- https://alphaxiv.org/abs/2504.08748 (MRAG)
- https://alphaxiv.org/abs/2504.12330 ([[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]])
- https://alphaxiv.org/abs/2503.12759 ([[RAG-RL]])
- https://alphaxiv.org/abs/2601.02993 ([[Stable-RAG]])
- https://alphaxiv.org/abs/2505.03275 ([[RAG-MCP]])
- https://alphaxiv.org/abs/2604.18509 ([[MASS-RAG]])

## Tổng quan
Agentic RAG tích hợp các [[AI Agent]] tự trị vào pipeline RAG thông qua 4 mẫu thiết kế (design patterns): Phản chiếu (Reflection), Lập kế hoạch ([[Cursor (Plan Mode)]]), Sử dụng công cụ (Tool Use), và Hợp tác đa tác nhân (Multi-Agent Collaboration).

Liên kết bài báo: `https://alphaxiv.org/abs/2501.09136`. Xem thêm: [[A-RAG]], [[AI Agent]], [[Modular RAG]].

---