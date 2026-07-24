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

## Nguồn gốc
- Paper gốc: <https://alphaxiv.org/abs/2501.09136>

## Cập nhật [2026-07-24]

Advanced RAG là thế hệ thứ hai của [[Retrieval Augmented Generation]], tập trung vào việc tối ưu hóa quá trình truy xuất thông tin thông qua các kỹ thuật tiền xử lý (pre-retrieval) và hậu xử lý (post-retrieval). Mục tiêu là cải thiện độ chính xác và liên quan của các tài liệu được truy xuất, từ đó nâng cao chất lượng câu trả lời của [[Large Language Model]] (LLM).

**Các kỹ thuật Pre-retrieval (Tiền truy xuất):**
Các kỹ thuật này được áp dụng trước khi thực hiện bước truy xuất chính để cải thiện chất lượng của truy vấn hoặc chuẩn bị dữ liệu:
*   [[Query Rewriting (RAG)]] (RRR): Sử dụng một [[Large Language Model]] nhỏ hơn (ví dụ: T5-large) để viết lại truy vấn ban đầu, thường được tối ưu hóa bằng [[Học tăng cường]] (RL).
*   [[HyDE (RAG)]]: Tạo ra một tài liệu giả định (hypothetical document) dựa trên truy vấn, sau đó sử dụng embedding của tài liệu giả định này để thực hiện truy xuất.
*   [[Query Expansion (RAG)]]: Mở rộng truy vấn ban đầu thành nhiều truy vấn con hoặc các từ khóa liên quan để tăng khả năng tìm thấy các tài liệu phù hợp. Kỹ thuật này có liên quan đến [[Query Decomposition (RAG)]].

**Các kỹ thuật Post-retrieval (Hậu truy xuất):**
Các kỹ thuật này được áp dụng sau khi các tài liệu đã được truy xuất nhưng trước khi chúng được đưa vào LLM để tạo sinh:
*   [[Re-ranking (RAG)]]: Sắp xếp lại thứ tự các kết quả truy xuất để ưu tiên các tài liệu có liên quan cao nhất. Kỹ thuật này thường sử dụng các mô hình [[Re-ranking]] chuyên biệt.
*   [[Chunk Compression (RAG)]]: Loại bỏ các token dư thừa hoặc không cần thiết từ các đoạn văn (chunks) được truy xuất để giảm kích thước ngữ cảnh, ví dụ sử dụng [[LLMLingua]].
*   [[Small-to-Big Retrieval]]: Ban đầu truy xuất các chunks nhỏ để xác định sự liên quan, sau đó cung cấp các chunks lớn hơn, đầy đủ ngữ cảnh hơn cho giai đoạn tạo sinh của LLM.

Advanced RAG đã cải thiện đáng kể hiệu suất so với [[Naive RAG]] bằng cách giải quyết các vấn đề về hiểu truy vấn và nhiễu truy xuất, mở đường cho sự phát triển của [[Modular RAG]] và các biến thể chuyên biệt khác.

## Cập nhật [2026-07-24]

A-RAG (Agentic [[Retrieval Augmented Generation]]) là một biến thể tiên tiến của [[Retrieval Augmented Generation]], được đề xuất vào năm 2026, tập trung vào việc sử dụng các giao diện truy xuất phân cấp (hierarchical retrieval interfaces) và tận dụng khả năng suy luận mạnh mẽ của các [[Frontier LLMs]].

**Mục tiêu:**
*   Cải thiện khả năng truy xuất và suy luận cho các truy vấn phức tạp, đặc biệt là những truy vấn yêu cầu hiểu biết sâu rộng và khả năng tổng hợp thông tin từ nhiều nguồn.
*   Tận dụng tối đa sức mạnh của các [[Large Language Model]] (LLM) tiên tiến nhất ([[Frontier LLMs]]) trong việc điều phối quá trình truy xuất.

**Cách thức hoạt động:**
A-RAG được thiết kế với một kiến trúc phân cấp, nơi các [[AI Agent]] hoặc các module RAG hoạt động ở các cấp độ trừu tượng khác nhau. Các tác nhân cấp cao hơn có thể đưa ra các quyết định chiến lược về việc truy xuất, trong khi các tác nhân cấp thấp hơn thực hiện các tác vụ truy xuất cụ thể.

*   **Giao diện truy xuất phân cấp**: Cho phép hệ thống truy xuất thông tin ở các mức độ chi tiết khác nhau, từ các khái niệm tổng quát đến các chi tiết cụ thể, tùy thuộc vào yêu cầu của truy vấn.
*   **Tận dụng suy luận của [[Frontier LLMs]]**: Các LLM tiên tiến nhất được sử dụng không chỉ để tạo sinh câu trả lời mà còn để thực hiện các tác vụ suy luận phức tạp, lập kế hoạch truy xuất, và đánh giá chất lượng thông tin được truy xuất. Điều này giúp hệ thống đưa ra các quyết định thông minh hơn về cách tương tác với [[Knowledge base|cơ sở tri thức]].

A-RAG đại diện cho một bước tiến trong Agentic RAG, hướng tới việc xây dựng các hệ thống RAG tự chủ và có khả năng suy luận cao hơn, có thể xử lý các tác vụ [[Multi-hop Question Answering (QA)]] và tổng hợp tri thức phức tạp một cách hiệu quả.

## Cập nhật [2026-07-24]

Agentic RAG là một biến thể tiên tiến của [[Retrieval Augmented Generation]] (RAG) tích hợp các [[AI Agent]] tự chủ vào quy trình. Thay vì một luồng cố định, các tác nhân này có thể lập kế hoạch, suy luận, sử dụng công cụ và cộng tác để thực hiện các tác vụ phức tạp, từ đó nâng cao khả năng của RAG.

**Mục tiêu:**
*   **Tự chủ và linh hoạt:** Các tác nhân có thể tự đưa ra quyết định về khi nào, cái gì và làm thế nào để truy xuất, xử lý thông tin.
*   **Giải quyết tác vụ phức tạp:** Xử lý các truy vấn [[Thuật toán — Multi-hop & Bandit|đa bước]], yêu cầu lập kế hoạch và sử dụng nhiều công cụ.
*   **Cải thiện hiệu suất:** Tối ưu hóa quy trình RAG bằng cách điều chỉnh động các bước dựa trên ngữ cảnh và mục tiêu.

**Phân loại (Taxonomy):**
[[Agentic RAG Taxonomy]] bao gồm các loại hình chính:
*   **Single-Agent Router:** Một tác nhân điều phối chính.
*   **Multi-Agent:** Nhiều tác nhân hoạt động độc lập hoặc phối hợp.
*   **Hierarchical:** Các tác nhân được tổ chức theo cấp bậc (ví dụ: A-RAG).
*   **Corrective Agentic:** Các tác nhân đánh giá và điều chỉnh kết quả.
*   **Graph-Based Agentic:** Các tác nhân tương tác với [[Knowledge Graph]] (kết hợp với [[GraphRAG]]).

**Bốn Design Patterns (Mẫu thiết kế) chính:**
1.  **Reflection (Phản tư):** Các tác nhân có khả năng tự đánh giá hiệu suất, nhận diện lỗi và học hỏi từ kinh nghiệm. Ví dụ: [[Self-RAG]] sử dụng [[Reflection Tokens (Self-RAG)]].
2.  **Planning (Lập kế hoạch):** Các tác nhân có thể tạo ra một kế hoạch hành động tuần tự để đạt được mục tiêu, bao gồm các bước truy xuất, xử lý và tạo sinh.
3.  **Tool Use (Sử dụng công cụ):** Các tác nhân có khả năng lựa chọn và sử dụng các công cụ bên ngoài (ví dụ: API, máy tính, công cụ tìm kiếm web) để thu thập thông tin hoặc thực hiện các phép tính.
4.  **Multi-Agent Collaboration (Cộng tác đa tác nhân):** Nhiều tác nhân làm việc cùng nhau, mỗi tác nhân có thể có một vai trò chuyên biệt, để giải quyết một vấn đề chung. Ví dụ: [[MASS-RAG]].

Agentic RAG là một hướng phát triển mạnh mẽ, kết hợp sức mạnh của [[Large Language Model]] với khả năng tự chủ của [[AI Agent]] để tạo ra các hệ thống [[Retrieval Augmented Generation]] thông minh và linh hoạt hơn.