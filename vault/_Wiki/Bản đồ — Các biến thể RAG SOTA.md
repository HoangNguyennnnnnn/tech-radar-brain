---
aliases:
- Tổng quan các biến thể RAG SOTA
source_count: 2
sources: ["2026-06-21_SOTA_RAG_Variants_Overview"]
status: review
tags: ["type/moc"]
type: "moc"
updated: '2026-09-18'
summary: "Bản đồ — Các biến thể RAG SOTA tổng quan sự tiến hóa của các kiến trúc RAG từ Naive RAG đến Modular RAG, Agentic RAG và Multimodal RAG."
---

# Bản đồ — Các biến thể RAG SOTA

Tổng quan phân loại các kiến trúc [[Retrieval Augmented Generation]], từ [[Naive RAG]] tuyến tính đến các mô hình [[Modular RAG]], [[Agentic RAG]] và [[Multimodal RAG]] tích hợp đa phương thức.

## Tiến trình Phát triển Kiến trúc RAG

Sự tiến hóa của các hệ thống tăng cường truy hồi bắt đầu từ [[Naive RAG]], theo đuổi một quy trình tuyến tính gồm Index, Retrieve và Generate. Cơ chế toán học của [[Naive RAG]] được biểu diễn qua công thức:
\[ y = \mathrm{LLM}([D_q, q]) \]
trong đó $D_q$ đại diện cho các top-$k$ chunk dựa trên [[Cosine similarity]] với truy vấn $q$.

Để khắc phục các giới hạn tuyến tính, [[Advanced RAG]] tối ưu hóa khâu truy hồi thông qua việc bổ sung các bước tiền xử lý và hậu xử lý như [[Query Rewriting (RAG)]] và [[Re-ranking (RAG)]]. Trong đó, Query Rewriting kết hợp một mô hình ngôn ngữ nhỏ như T5-large với [[Học tăng cường]] ([[Học tăng cường]]). Đồng thời, quá trình hậu xử lý áp dụng [[Chunk Compression (RAG)]] sử dụng [[LLMLingua]] để loại bỏ các token dư thừa.

Nền tảng linh hoạt hơn xuất hiện ở [[Modular RAG]], được nghiên cứu chi tiết tại [AlphaXiv](https://alphaxiv.org/abs/2407.21059) [[Modular RAG link]]. Kiến trúc này sử dụng các module linh hoạt, có thể cấu hình lại theo mô hình 3 tầng gồm Module, Sub-module và Operator. Các mô hình [[Modular RAG Flow Patterns]] sở hữu 6 mẫu dòng chảy bao gồm Linear, Conditional, Branching, Looping và Tuning.

## Các Hướng Tiếp Cận Động và Chủ Động

Các hệ thống hiện đại chuyển dịch sang các cơ chế thích ứng thời gian thực:
- **[[Self-RAG]]**: Huấn luyện các mô hình lớn tự sinh ra các reflection token bao gồm Retrieve, IsREL, IsSUP và IsUSE để kiểm soát chất lượng sinh văn bản.
- **[[FLARE]]**: Viết tắt của Forward-Looking Active Retrieval, sử dụng các vòng lặp điều kiện để kích hoạt truy hồi dựa trên xác suất token.
- **[[Corrective RAG]]**: Đánh giá các điểm số chất lượng sau truy hồi để quyết định sử dụng kết quả, tìm kiếm trên web, hoặc kết hợp các nguồn dữ liệu lại với nhau.

Bên cạnh đó, các hệ thống đồ thị như [[GraphRAG]] tích hợp các [[Knowledge Graph]] để cung cấp khả năng Node Connectivity, Hierarchical Knowledge và [[Thuật toán — Multi-hop & Bandit|Multi-hop]] Reasoning (nghiên cứu tại [AlphaXiv](https://alphaxiv.org/abs/2506.05690) [[GraphRAG|Graph RAG]] link). Để tổng quát hóa việc truy hồi đồ thị qua nhiều miền, [[GFM-RAG]] sử dụng một Graph Foundation Model ([AlphaXiv](https://alphaxiv.org/abs/2502.01113) [[GFM-RAG]] link).

## Agentic RAG và Các Mô Hình Tiên Tiến Thế Hệ Mới

[[Agentic RAG]] nhúng các [[AI Agent]] tự trị vào chuỗi xử lý RAG thông qua 4 mẫu thiết kế cốt lõi: Reflection, Planning, Tool Use và Multi-Agent Collaboration (nghiên cứu tại [AlphaXiv](https://alphaxiv.org/abs/2501.09136) [[Agentic RAG]] link). 

Đến năm 2026, [[A-RAG]] ra mắt, tận dụng các giao diện truy hồi phân cấp kết hợp với khả năng suy luận của [[Frontier LLMs]] ([AlphaXiv](https://alphaxiv.org/abs/2602.03442) [[A-RAG]] link). Đối với dữ liệu đa dạng, [[Multimodal RAG]] cho phép xử lý đồng thời văn bản, hình ảnh và video. Sự hội tụ của các xu hướng này tạo nên [[HM-RAG]] (Hierarchical Multi-Agent [[Multimodal RAG]]), được giới thiệu tại [AlphaXiv](https://alphaxiv.org/abs/2504.12330) [[HM-RAG (Hierarchical Multi-Agent Multimodal RAG)|HM-RAG]] link.

| Biến thể RAG | Đặc điểm Cốt lõi | Nguồn Tài liệu / Liên kết |
| :--- | :--- | :--- |
| **[[Modular RAG]]** | Cấu trúc 3 tầng, 6 mẫu dòng chảy linh hoạt | [AlphaXiv 2407.21059](https://alphaxiv.org/abs/2407.21059) |
| **[[Agentic RAG]]** | 4 mẫu thiết kế agent tự trị | [AlphaXiv 2501.09136](https://alphaxiv.org/abs/2501.09136) |
| **[[GraphRAG]]** | [[Knowledge Graph|Đồ thị tri thức]], đa chặng ([[Thuật toán — Multi-hop & Bandit|multi-hop]]) | [AlphaXiv 2506.05690](https://alphaxiv.org/abs/2506.05690) |
| **[[GFM-RAG]]** | Mô hình nền tảng đồ thị (Graph Foundation Model) | [AlphaXiv 2502.01113](https://alphaxiv.org/abs/2502.01113) |
| **[[A-RAG]]** | Truy hồi phân cấp kết hợp frontier LLM (2026) | [AlphaXiv 2602.03442](https://alphaxiv.org/abs/2602.03442) |
| **MRAG** | Hệ thống truy hồi tiên tiến | [AlphaXiv 2504.08748](https://alphaxiv.org/abs/2504.08748) |
| **HM-RAG** | Đa tác nhân phân cấp và đa phương thức | [AlphaXiv 2504.12330](https://alphaxiv.org/abs/2504.12330) |
| **[[RAG-RL]]** | Tăng cường học tập trong RAG | [AlphaXiv 2503.12759](https://alphaxiv.org/abs/2503.12759) |
| **[[Stable-RAG]]** | Ổn định hóa hệ thống tăng cường truy hồi | [AlphaXiv 2601.02993](https://alphaxiv.org/abs/2601.02993) |
| **[[RAG-MCP]]** | Giao thức ngữ cảnh mô hình cho RAG | [AlphaXiv 2505.03275](https://alphaxiv.org/abs/2505.03275) |
| **[[MASS-RAG]]** | Kiến trúc RAG quy mô lớn | [AlphaXiv 2604.18509](https://alphaxiv.org/abs/2604.18509) |

## Liên quan
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[RAG truyền thống]]
- [[RAG-RL]]
- [[Các thế hệ phát triển RAG (SOTA)]]

## Cập nhật [2026-09-18]

[[Retrieval Augmented Generation]] (RAG) đã phát triển qua ba thế hệ chính, từ các hệ thống tuyến tính đơn giản đến các kiến trúc mô-đun linh hoạt và các biến thể chuyên biệt tích hợp các kỹ thuật tiên tiến. Bức tranh tổng thể về các biến thể RAG hiệu quả SOTA (State-of-the-Art) hiện nay bao gồm:

**1. Ba thế hệ RAG:**
*   [[Naive RAG]]: Nền tảng ban đầu với quy trình tuyến tính.
*   [[Advanced RAG]]: Tối ưu hóa quá trình [[Information retrieval|truy xuất thông tin]] bằng các kỹ thuật tiền và hậu xử lý.
*   [[Modular RAG]]: Kiến trúc linh hoạt, cho phép tái cấu hình các module như LEGO.

**2. Các biến thể chuyên biệt SOTA:**
Từ [[Modular RAG]] đã phân nhánh ra nhiều hướng chuyên biệt, giải quyết các thách thức cụ thể và mở rộng khả năng của RAG:
*   [[Self-RAG]]: Huấn luyện [[Large Language Model]] (LLM) tự quyết định khi nào cần truy xuất và đánh giá chất lượng thông tin.
*   [[FLARE]]: Kỹ thuật truy xuất chủ động, lặp lại có điều kiện dựa trên xác suất token.
*   [[Corrective RAG]] (CRAG): Đánh giá chất lượng thông tin sau truy xuất và điều chỉnh chiến lược.
*   [[GraphRAG]]: Tích hợp [[Knowledge Graph]] để cải thiện khả năng suy luận [[Thuật toán — Multi-hop & Bandit|đa bước]] và cấu trúc tri thức.
*   [[Agentic RAG]]: Nhúng các [[AI Agent]] tự chủ vào quy trình RAG để thực hiện các tác vụ phức tạp.
*   [[A-RAG]]: Giao diện truy xuất phân cấp, tận dụng khả năng suy luận của các [[Frontier LLMs]].
*   [[Multimodal RAG]] (MRAG): Xử lý đồng thời nhiều loại dữ liệu như văn bản, hình ảnh, video.
*   [[HM-RAG]]: Một biến thể hội tụ nhiều xu hướng SOTA, kết hợp truy xuất phân cấp, đa tác nhân và đa phương thức.

**3. Hướng nghiên cứu nổi bật:**
Các hướng nghiên cứu tiếp theo tập trung vào việc khắc phục các hạn chế hiện có và mở rộng ứng dụng của RAG:
*   [[RAG-RL]]: Sử dụng [[Học tăng cường]] để huấn luyện cả bộ truy xuất và bộ tạo sinh.
*   [[Stable-RAG]]: Giải quyết vấn đề [[Hallucination (LLM)]] do thứ tự tài liệu.
*   [[RAG-MCP]]: Giải quyết vấn đề [[Prompt Bloat]] khi lựa chọn từ hàng ngàn công cụ.
*   [[MASS-RAG]]: Tổng hợp đa tác nhân để xử lý ngữ cảnh nhiễu.