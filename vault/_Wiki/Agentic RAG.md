---
type: note
source_count: 2
sources:
- 2026-06-21_SOTA_RAG_Variants_Overview
- 2026-06-21_250212110_A-MEM_Agentic_Memory_for_LLM_A
status: review
tags:
- type/note
updated: '2026-12-06'
summary: Agentic RAG là paradigm SOTA tích hợp autonomous AI agents vào pipeline RAG,
  cho phép hệ thống tự lập kế hoạch, suy luận và sử dụng công cụ linh hoạt.
aliases:
- Agentic Retrieval-Augmented Generation
---

**Agentic RAG** (còn gọi là **Agentic [[Retrieval Augmented Generation|Retrieval-Augmented Generation]]**, **RAG tác tử**; arXiv:2501.09136, Aditi Singh et al.) là paradigm SOTA nhất hiện tại, phương pháp tăng cường mô hình ngôn ngữ lớn ([[Large Language Model]] — LLM) thông qua khả năng tự điều phối linh hoạt quá trình truy xuất kiến thức bằng cách nhúng các [[AI Agent]] tự trị (**autonomous AI agents**) vào pipeline RAG. Thay vì một luồng cố định (rigid pipeline) với các bước tuần tự cứng nhắc, các tác nhân này sử dụng các quyết định động và chiến lược tìm kiếm lặp để tự lập kế hoạch, suy luận, sử dụng công cụ và cộng tác nhằm thực hiện các tác vụ phức tạp.

Phương pháp Retrieval-Augmented Generation (RAG) đã chứng minh là một kỹ thuật mạnh mẽ nhằm tăng cường năng lực của [[Large Language Model]] (LLM) bằng cách tích hợp trực tiếp các nguồn tri thức bên ngoài [18, 6, 10]. Tuy nhiên, các phương pháp RAG hiện có đang đối mặt với những hạn chế nghiêm trọng khi xử lý các nhiệm vụ thực tế đa dạng. Nguyên nhân chính bắt nguồn từ việc chúng hoàn toàn phụ thuộc vào cấu trúc cố định và quy trình làm việc cố định (static workflow), làm giảm khả năng tổng quát hóa trong môi trường mới và tạo ra hiệu quả tương tác dài hạn rất hạn chế.

Theo [[Bản đồ — Các biến thể RAG SOTA]], Agentic RAG là một nhánh tiến hóa trực tiếp từ [[Modular RAG]], nâng cao khả năng tự quyết của hệ thống. (Xem thêm: [[A-RAG]], [[AI Agent]], [[Modular RAG]]; liên kết bài báo: `https://alphaxiv.org/abs/2501.09136`).

## Mục tiêu
*   **Tự chủ và linh hoạt:** Các tác nhân có thể tự đưa ra quyết định về khi nào, cái gì và làm thế nào để truy xuất, xử lý thông tin.
*   **Giải quyết tác vụ phức tạp:** Xử lý các truy vấn [[2WikiMultiHopQA (Benchmark)|đa bước]] ([[Thuật toán — Multi-hop & Bandit|multi-hop]]), yêu cầu lập kế hoạch và sử dụng nhiều công cụ.
*   **Cải thiện hiệu suất:** Tối ưu hóa quy trình RAG bằng cách điều chỉnh động các bước dựa trên ngữ cảnh và mục tiêu.

## Quy trình Chuẩn của RAG so với Agentic RAG
Quy trình chuẩn của RAG [37, 34] vận hành theo chuỗi cố định gồm ba bước cơ bản:
1. Lập chỉ mục tài liệu thành các đoạn văn bản (chunks).
2. Truy xuất các đoạn liên quan dựa trên độ tương đồng ngữ nghĩa.
3. Bổ sung ngữ cảnh đã truy xuất trực tiếp vào prompt của LLM để mô hình sinh ra kết quả cuối cùng.

Ngược lại, hệ thống Agentic RAG áp dụng cơ chế tự chủ thông minh của [[AI Agent]] nhằm vượt qua các rào cản của quy trình tuần tự tĩnh [4, 14, 38].

| Đặc điểm | Quy trình chuẩn RAG (Standard RAG) [37, 34] | Agentic RAG [4, 14, 38] |
| :--- | :--- | :--- |
| **Cấu trúc & Quy trình** | Cố định, xử lý tuần tự một lượt | Linh hoạt, điều phối động theo thời gian thực |
| **Quyết định truy xuất** | Luôn thực hiện truy xuất thụ động theo câu hỏi | Quyết định động thời điểm và nội dung cần truy xuất |
| **Định hướng truy vấn** | Dựa trên so khớp độ tương đồng ngữ nghĩa trực tiếp từ câu hỏi | Tạo phản hồi giả định để định hướng và dẫn dắt truy xuất |
| **Chiến lược tìm kiếm** | Không thay đổi trong suốt quá trình xử lý | Tinh chỉnh chiến lược tìm kiếm dựa trên kết quả trung gian |
| **Khả năng tổng quát** | Kém trong môi trường mới, tương tác dài hạn hạn chế | Khả năng thích ứng cao với các nhiệm vụ đa dạng và phức tạp |

## Cơ chế Vận hành Cốt lõi của Agentic RAG
Các hệ thống Agentic RAG vận hành với ba năng lực phản hồi và định tuyến thông minh:

- **Quyết định động về thời điểm và nội dung:** Thay vì tự động truy xuất cho mọi truy vấn, hệ thống tự đánh giá xem liệu kiến thức nội tại có đủ hay không để quyết định thời điểm chính xác cần truy xuất cũng như nội dung cụ thể cần tìm kiếm.
- **Tạo phản hồi giả định (Hypothetical Responses):** Hệ thống sinh ra phản hồi giả định nhằm thiết lập ngữ cảnh mục tiêu, qua đó dẫn dắt và định hướng truy xuất các tài liệu chính xác hơn.
- **Tinh chỉnh chiến lược dựa trên kết quả trung gian:** Thay vì dừng lại sau một lần tìm kiếm duy nhất, agent đánh giá kết quả trung gian vừa thu thập được để điều chỉnh, tái xây dựng truy vấn hoặc thay đổi nguồn tìm kiếm nếu thông tin chưa đầy đủ hoặc chưa thỏa mãn yêu cầu.

## Bốn Design Patterns (Mẫu thiết kế) chính
1.  **Reflection (Phản tư / Phản chiếu / Tự đánh giá):** Các tác nhân có khả năng tự đánh giá hiệu suất, nhận diện lỗi và học hỏi từ kinh nghiệm. Ví dụ tiêu biểu là [[Self-RAG]] sử dụng các reflection tokens ([Retrieve], [IsREL], [IsSUP], [IsUSE]).
2.  **Planning (Lập kế hoạch / Phân rã task):** Các tác nhân có thể tạo ra một kế hoạch hành động tuần tự để đạt được mục tiêu, bao gồm các bước truy xuất, xử lý và tạo sinh (tương đồng cách tiếp cận như [[Cursor (Plan Mode)]]).
3.  **Tool Use (Sử dụng công cụ):** Các tác nhân có khả năng lựa chọn và sử dụng các công cụ bên ngoài (ví dụ: web search, SQL, APIs, máy tính) để thu thập thông tin hoặc thực hiện các phép tính.
4.  **Multi-Agent Collaboration (Hợp tác / Cộng tác đa tác nhân):** Nhiều tác nhân làm việc cùng nhau, mỗi tác nhân có một vai trò chuyên biệt, để giải quyết một vấn đề chung. Ví dụ: [[MASS-RAG]].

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
- [[RAGAS (Retrieval Augmented Generation Assessment)]]
- [[RAG Research Links Collection]]
- [[Các thế hệ phát triển RAG (SOTA)]]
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