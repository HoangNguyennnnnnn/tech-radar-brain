---
source_count: 3
sources:
- 00_Inbox/2026-06-21_SOTA_RAG_Variants_Overview.md
- '[[2026-07-23_220513147_Matryoshka|2026-07-23 220513147 Matryoshka]]'
- '[[2026-06-21_SOTA_RAG_Variants_Overview|2026-06-21 SOTA RAG Variants Overview]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Các biểu diễn vector đa dung lượng chứa thông tin ở nhiều mức độ chi tiết, cho phép linh hoạt lựa chọn số chiều dựa trên tài nguyên."
aliases: []
---

# Matryoshka Representations

**Matryoshka Representations** là các biểu diễn linh hoạt, đa dung lượng (multi-fidelity) được tạo ra thông qua kỹ thuật [[Matryoshka Representation Learning (MRL)]]. Chúng được thiết kế để chứa đựng thông tin ở nhiều mức độ chi tiết khác nhau trong cùng một vector embedding duy nhất.

## Đặc điểm
*   **Cấu trúc lồng nhau (Nested Structure):** Tương tự như búp bê [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]], các m-chiều đầu tiên của một [[Thuật toán — Embeddings (EmbeddingGemma)|Matryoshka]] Representation là một vector chiều thấp giàu thông tin. Vector này có độ chính xác tương đương với một biểu diễn m-chiều được huấn luyện độc lập, nhưng không tốn thêm chi phí huấn luyện.
*   **[[Coarse-to-fine representations]]:** Lượng thông tin trong biểu diễn tăng lên theo số chiều được sử dụng, tạo ra một biểu diễn từ thô đến tinh. Các chiều đầu tiên cung cấp thông tin tổng quát, trong khi việc bổ sung thêm chiều sẽ cung cấp các chi tiết tinh tế hơn.
*   **Đa dung lượng (Multi-fidelity):** Cung cấp sự linh hoạt cho phép hệ thống lựa chọn số chiều phù hợp nhất dựa trên các ràng buộc về tài nguyên và yêu cầu độ chính xác của tác vụ.

## Triển khai (Deployment)
Nhờ các đặc tính này, Matryoshka Representations cho phép [[Adaptive Deployment (MRL)]] và [[Adaptive Retrieval (MRL)]] mà không cần thêm chi phí huấn luyện hoặc triển khai đáng kể. Chúng đảm bảo sự cân bằng gần tối ưu giữa độ chính xác và chi phí tính toán (accuracy-vs-compute trade-off), làm cho chúng trở thành một thành phần lý tưởng cho các hệ thống [[Machine Learning]] trong thế giới thực.

## Liên quan
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]