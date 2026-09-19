---
aliases: ["Cosine", "Độ tương đồng cosine", "cosine similarity", "Cosine Distance Metric"]
source_count: 3
sources:
- '[[Cosine_similarity|Wikipedia: Cosine similarity]]'
- 00_Inbox\Cosine_similarity.md
- '[[Cosine_similarity|Cosine similarity]]'
status: evergreen
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Độ đo góc giữa hai véc-tơ trong không gian tích trong, dùng để lượng hóa mức độ tương đồng ngữ nghĩa trong các hệ thống LLM."
---

# Cosine similarity

*Type: Thuật toán / Độ đo toán học* | *Summary: Độ đo góc giữa hai véc-tơ trong không gian tích trong, dùng để lượng hóa mức độ tương đồng ngữ nghĩa.*
*Aliases: Cosine Measure, Độ tương đồng Cosine, Cosine Distance Metric*

## Bản chất toán học và Công thức

Cosine similarity là một độ đo toán học được sử dụng để xác định mức độ tương đồng giữa hai véc-tơ khác không được định nghĩa trong một không gian tích trong. Về mặt hình học, Cosine similarity biểu diễn giá trị cosin của góc tạo bởi hai véc-tơ đó. 

Công thức tính toán dựa trên tích vô hướng chia cho tích độ dài của hai véc-tơ:

\[ \text{Cosine Similarity} = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|} = \frac{\sum_{i=1}^{n} u_i v_i}{\sqrt{\sum_{i=1}^{n} u_i^2} \sqrt{\sum_{i=1}^{n} v_i^2}} \]

Trong [[Thuật toán — Embeddings (EmbeddingGemma)]] và [[Vector Database]], độ đo này đóng vai trò cốt lõi trong việc so khớp văn bản, truy vấn thông tin [[Information retrieval]] và [[Semantic Search]] nhằm tìm kiếm các [[Approximate Nearest Neighbor]] dựa trên [[Kỹ thuật Tokenization và Biểu diễn Không gian Vector trong LLM]].

## Các trường hợp biên và Giá trị đặc trưng

Thang đo của Cosine similarity dao động trong khoảng từ \(-1\) đến \(+1\), phản ánh các mối quan hệ hình học cụ thể sau giữa hai véc-tơ:

* **Tương đồng tuyệt đối (\(+1\)):** Hai véc-tơ tỉ lệ thuận với nhau, chỉ hướng về hoàn toàn cùng một phía trong không gian véc-tơ.
* **Trực giao hoàn toàn (\(0\)):** Hai véc-tơ vuông góc với nhau, không có điểm chung hay sự trùng lặp nào về mặt biểu diễn (ví dụ: các chiều từ vựng hoàn toàn độc lập).
* **Đối nghịch hoàn toàn (\(-1\)):** Hai véc-tơ chỉ theo hai hướng ngược chiều nhau hoàn toàn trong không gian.

Các tính chất này được ứng dụng rộng rãi bên cạnh các độ đo khác như Cosine similarity trong các hệ thống [[Hybrid Retrieval (GraphRAG)]] và [[Thuật toán — Hybrid Search]] để tối ưu hóa hiệu năng [[Retrieval & Search Performance Metrics]].