---
source_count: 1
sources:
- '[[2026-07-23_260609659_LCLM-ContextCompression|2026-07-23 260609659 LCLM-ContextCompression]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Các nhúng liên tục đại diện cho các khối token đầu vào đã được nén, đóng vai trò là ngữ cảnh cô đọng cho bộ giải mã LLM."
aliases: []
---

# Latent token

Trong ngữ cảnh của [[Latent Context Language Models (LCLMs)]] và [[Nén soft-token]], latent token là các nhúng liên tục (continuous [[Thuật toán — Embeddings (EmbeddingGemma)|embeddings]]) đại diện cho các khối token đầu vào thô đã được nén. Chúng còn được gọi là "soft token".

**Vai trò:**
*   **Đại diện nén:** Các latent token đóng vai trò là một dạng đại diện cô đọng của ngữ cảnh đầu vào dài.
*   **Đầu vào cho bộ giải mã:** Thay vì cung cấp toàn bộ chuỗi token gốc cho bộ giải mã [[Large Language Model]], một chuỗi ngắn hơn gồm các latent token được sử dụng làm "ngữ cảnh tiềm ẩn" (latent context). Điều này giúp giảm đáng kể yêu cầu về bộ nhớ và tính toán.
*   **Tạo bởi Encoder:** Trong kiến trúc [[encoder-decoder compressor]] của LCLM, encoder xử lý các khối token đầu vào và một [[Pooling method (LCLM)]] tổng hợp các trạng thái ẩn thành các latent token này.

Việc sử dụng latent token là chìa khóa để đạt được [[Nén ngữ cảnh end-to-end]] hiệu quả mà vẫn bảo toàn chất lượng mô hình.

## Liên quan
- [[LCLM (Latent Context Language Models)]]
- [[Disposable LoRA module]]
- [[Latent Context Compilation]]
- [[Long-Context Language Model Inference]]
- [[Nén KV Cache]]
- [[Buffer Tokens]]
- [[Encoder-decoder compressor]]
- [[Agentic System with Latent Context]]
- [[Nén hard-token]]