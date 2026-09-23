---
type: concept
source_count: 1
sources:
- 2026-07-23_220513147_Matryoshka
status: draft
tags:
- type/concept
updated: '2026-09-23'
summary: Phương pháp tăng tốc truy hồi quy mô lớn bằng cách kết hợp rút gọn danh sách
  (shortlisting) và xếp hạng lại (re-ranking) dựa trên Matryoshka Representations.
aliases:
- Adaptive Retrieval and Classification
- Funnel Retrieval
- Truy hồi thích ứng
---

# Adaptive Retrieval (MRL)

Adaptive Retrieval (MRL) là một ứng dụng quan trọng của [[Matryoshka Representation Learning (MRL)]] trong các hệ thống truy hồi quy mô lớn, như [[Vector Database]] và [[Semantic Search]]. Nó tận dụng tính chất [[Coarse-to-fine representations]] của [[Matryoshka Representations]] để tăng tốc độ truy hồi mà không làm giảm đáng kể độ chính xác.

**Cơ chế:**
Adaptive Retrieval (MRL) hoạt động theo hai bước chính:
1.  **Rút gọn danh sách (Shortlisting):** Khi nhận được một truy vấn, hệ thống sử dụng một vài chiều đầu tiên (biểu diễn "thô") của embedding truy vấn để nhanh chóng rút gọn danh sách các ứng viên truy hồi tiềm năng từ một tập dữ liệu lớn. Bước này rất nhanh vì chỉ xử lý các vector có kích thước nhỏ.
2.  **Xếp hạng lại (Re-ranking):** Sau khi có danh sách ứng viên đã được rút gọn, hệ thống sử dụng nhiều chiều hơn (biểu diễn "tinh") của embedding để xếp hạng lại các ứng viên này một cách chính xác hơn.

**Lợi ích:**
Một triển khai đơn giản của phương pháp này có thể mang lại:
*   Tăng tốc độ lý thuyết (FLOPS) lên đến 128 lần.
*   Tăng tốc độ thực tế (wall-clock time) lên đến 14 lần so với một hệ thống truy hồi một lần (single-shot retrieval) sử dụng vector embedding tiêu chuẩn.
*   Độ chính xác truy hồi vẫn tương đương với truy hồi một lần, cho thấy sự cân bằng hiệu quả giữa tốc độ và chất lượng.

Adaptive Retrieval (MRL) là một minh chứng rõ ràng về khả năng của [[Adaptive Deployment (MRL)]] trong việc cải thiện hiệu suất và hiệu quả của các hệ thống truy hồi trong các ứng dụng thực tế.

## Liên quan
- Adaptive Retrieval (MRL)
- [[Modular RAG]]
- [[Retrieval Augmented Generation]]
- [[Adaptive Classification (MRL)]]

## Cập nhật [2026-09-23]

Tóm tắt một dòng: Các phương pháp truy hồi và phân loại thích ứng dựa trên [[Matryoshka Representation Learning (MRL)]] giúp tối ưu hiệu năng thông qua cơ chế lọc ngắn (shortlisting) và phễu (funnel).

## Liên quan
- [[Information retrieval]]
- [[Retrieval & Search Performance Metrics]]
- [[Matryoshka Representation Learning]]
- [[Adaptive Deployment (MRL)]]
- [[Adaptive Classification (MRL)]]
- Adaptive Retrieval (MRL)