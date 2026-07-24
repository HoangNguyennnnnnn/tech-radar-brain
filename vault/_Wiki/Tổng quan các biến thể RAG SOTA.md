---
source_count: 1
sources:
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Tổng quan các biến thể RAG SOTA

[[Retrieval Augmented Generation]] (RAG) đã phát triển qua ba thế hệ chính, từ các hệ thống tuyến tính đơn giản đến các kiến trúc mô-đun linh hoạt và các biến thể chuyên biệt tích hợp các kỹ thuật tiên tiến. Bức tranh tổng thể về các biến thể RAG hiệu quả SOTA (State-of-the-Art) hiện nay bao gồm:

**1. Ba thế hệ RAG:**
*   [[Naive RAG]]: Nền tảng ban đầu với quy trình tuyến tính.
*   [[Advanced RAG]]: Tối ưu hóa quá trình truy xuất thông tin bằng các kỹ thuật tiền và hậu xử lý.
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

## Liên quan
- [[Retrieval-Augmented Generation]]
- [[Bandit Learning and Sub-Query Decomposition for Retrieval]]
- [[HyDE (RAG)]]
- [[Agentic RAG Taxonomy]]
- [[Bản đồ — Các biến thể RAG SOTA]]