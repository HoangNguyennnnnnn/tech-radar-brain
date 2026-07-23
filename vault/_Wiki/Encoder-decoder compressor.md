---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Encoder-decoder compressor

[[Encoder-decoder compressor]] là một kiến trúc mô hình được sử dụng để nén ngữ cảnh dài. Trong kiến trúc này, một encoder ánh xạ một chuỗi token đầu vào dài thành một chuỗi embedding tiềm ẩn (latent [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) ngắn hơn, sau đó được một decoder tiêu thụ.

**Cấu trúc hoạt động:**
*   **Encoder:** Nhận một chuỗi token đầu vào và xử lý nó để tạo ra một chuỗi [[Latent token]] đại diện cho thông tin nén.
*   **Decoder:** Sử dụng chuỗi [[Latent token]] này làm ngữ cảnh để tạo ra đầu ra mong muốn.

**Ứng dụng trong nén ngữ cảnh:**
Các bộ nén encoder-decoder là một giải pháp hấp dẫn về mặt lý thuyết cho vấn đề [[Nén ngữ cảnh end-to-end]] vì:
*   Quá trình nén có thể được song song hóa.
*   Tương thích với các công cụ suy luận [[Large Language Model]] (LLM) tiêu chuẩn.
*   Có khả năng mở rộng ngữ cảnh của decoder vượt xa độ dài ngữ cảnh tự nhiên của nó.

[[LCLM (Latent Context Language Models)]] là một họ các bộ nén encoder-decoder tiên tiến, được thiết kế để khắc phục những hạn chế của các phương pháp trước đây và đạt được hiệu suất nén cao mà vẫn duy trì chất lượng mô hình.

**Liên kết:**
*   [[LCLM (Latent Context Language Models)]]
*   [[Nén soft-token]]
*   [[Latent token]]
*   [[Nén ngữ cảnh end-to-end]]
*   [[Large Language Model]]
*   [[Kiến trúc Transformer]]

## Liên quan
- [[LLMLingua]]
- [[Amortized Compression]]
- [[Nén mô hình ngôn ngữ lớn]]